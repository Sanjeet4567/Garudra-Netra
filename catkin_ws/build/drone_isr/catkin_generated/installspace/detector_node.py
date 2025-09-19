#!/usr/bin/env python2
import rospy
import cv2
import numpy as np
from sensor_msgs.msg import Image
from cv_bridge import CvBridge
from drone_isr.msg import Target
# from image_transport.simple_subscriber import SimpleSubscriber if False else None  # placeholder

class DetectorNode:
    def __init__(self):
        ns = "detector"
        self.min_area = rospy.get_param(ns + "/min_area", 600)
        self.thresh = rospy.get_param(ns + "/threshold", 25)
        self.class_id = rospy.get_param(ns + "/class_id", "moving_object")
        self.publish_image = rospy.get_param(ns + "/publish_image", True)

        self.bridge = CvBridge()
        self.bg = None

        self.pub_target = rospy.Publisher("/detector/targets", Target, queue_size=10)
        self.pub_vis = rospy.Publisher("/detector/image", Image, queue_size=1) if self.publish_image else None
        rospy.Subscriber("/camera/image_raw", Image, self.cb_image, queue_size=1, buff_size=2**22)

    def cb_image(self, msg):
        frame = self.bridge.imgmsg_to_cv2(msg, "bgr8")
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        gray = cv2.GaussianBlur(gray, (21, 21), 0)

        if self.bg is None:
            self.bg = gray.astype("float")
            return

        cv2.accumulateWeighted(gray, self.bg, 0.5)
        delta = cv2.absdiff(gray, cv2.convertScaleAbs(self.bg))
        _, thresh = cv2.threshold(delta, self.thresh, 255, cv2.THRESH_BINARY)
        thresh = cv2.dilate(thresh, None, iterations=2)

        # OpenCV version handling (Python2 Jetson Nano may use cv2 3.2.0)
        contours_info = cv2.findContours(thresh, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        if len(contours_info) == 2:
            contours, _ = contours_info
        else:
            _, contours, _ = contours_info

        best = None
        for c in contours:
            area = cv2.contourArea(c)
            if area < self.min_area:
                continue
            x, y, w, h = cv2.boundingRect(c)
            conf = float(min(1.0, area / (self.min_area * 4.0)))
            if best is None or area > best[-1]:
                best = (x, y, w, h, conf, area)

        if best is not None:
            x, y, w, h, conf, _ = best
            t = Target()
            t.class_id = self.class_id
            t.confidence = conf
            t.x, t.y, t.w, t.h = x, y, w, h
            self.pub_target.publish(t)

            if self.pub_vis:
                vis = frame.copy()
                cv2.rectangle(vis, (x, y), (x + w, y + h), (0, 255, 0), 2)
                cv2.putText(vis,
                            "%s %.2f" % (self.class_id, conf),
                            (x, max(0, y - 5)),
                            cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 2)
                self.pub_vis.publish(self.bridge.cv2_to_imgmsg(vis, "bgr8"))

if __name__ == "__main__":
    rospy.init_node("detector_node")
    DetectorNode()
    rospy.spin()


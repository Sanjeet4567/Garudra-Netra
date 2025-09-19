#!/usr/bin/env python
# detector_motion.py  (Python2)
import rospy
import cv2
import numpy as np
from sensor_msgs.msg import Image
from cv_bridge import CvBridge
from garudnetra.msg import Detection

class MotionDetector(object):
    def __init__(self):
        rospy.init_node('detector_motion')
        self.min_area = rospy.get_param('~min_area', 600)
        self.threshold = rospy.get_param('~threshold', 25)
        self.publish_image = rospy.get_param('~publish_image', False)
        self.topic_image = rospy.get_param('~topic_image', '/camera/image_raw')
        self.bridge = CvBridge()
        self.bg = None
        self.pub = rospy.Publisher('/perception/detections', Detection, queue_size=10)
        if self.publish_image:
            self.pub_vis = rospy.Publisher('/perception/image', Image, queue_size=1)
        else:
            self.pub_vis = None
        rospy.Subscriber(self.topic_image, Image, self.cb_image, queue_size=1, buff_size=2**24)
        rospy.loginfo("MotionDetector ready, subscribing to %s", self.topic_image)

    def cb_image(self, msg):
        try:
            frame = self.bridge.imgmsg_to_cv2(msg, "bgr8")
        except Exception as e:
            rospy.logwarn("cv_bridge error: %s", e)
            return
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        gray = cv2.GaussianBlur(gray, (21,21), 0)
        if self.bg is None:
            self.bg = gray.astype("float")
            return
        cv2.accumulateWeighted(gray, self.bg, 0.5)
        delta = cv2.absdiff(gray, cv2.convertScaleAbs(self.bg))
        _, thresh = cv2.threshold(delta, self.threshold, 255, cv2.THRESH_BINARY)
        thresh = cv2.dilate(thresh, None, iterations=2)
        cnts, _ = cv2.findContours(thresh.copy(), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        best = None
        for c in cnts:
            area = cv2.contourArea(c)
            if area < self.min_area:
                continue
            x,y,w,h = cv2.boundingRect(c)
            conf = min(1.0, area / float(self.min_area * 4.0))
            if best is None or area > best[-1]:
                best = (x,y,w,h,conf,area)
        if best is not None:
            x,y,w,h,conf,_ = best
            d = Detection()
            d.class_name = "moving_object"
            d.confidence = float(conf)
            d.x_min = float(x)
            d.y_min = float(y)
            d.x_max = float(x + w)
            d.y_max = float(y + h)
            d.stamp = rospy.Time.now()
            self.pub.publish(d)
            if self.pub_vis:
                vis = frame.copy()
                cv2.rectangle(vis, (x,y), (x+w, y+h), (0,255,0), 2)
                cv_img_msg = self.bridge.cv2_to_imgmsg(vis, "bgr8")
                cv_img_msg.header.stamp = rospy.Time.now()
                self.pub_vis.publish(cv_img_msg)

if __name__ == "__main__":
    try:
        MotionDetector()
        rospy.spin()
    except rospy.ROSInterruptException:
        pass


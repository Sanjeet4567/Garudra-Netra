#!/usr/bin/env python2
import rospy
import cv2
from sensor_msgs.msg import Image
from cv_bridge import CvBridge

def gstreamer_csi_pipeline(width, height, fps, flip):
    return (
        "nvarguscamerasrc ! "
        "video/x-raw(memory:NVMM), framerate=%d/1 ! "
        "nvvidconv flip-method=%d ! "
        "video/x-raw, width=%d, height=%d, format=BGRx ! "
        "videoconvert ! video/x-raw, format=BGR ! appsink"
        % (fps, flip, width, height)
    )

class CameraNode:
    def __init__(self):
        ns = "camera"
        self.width = rospy.get_param(ns + "/width", 640)
        self.height = rospy.get_param(ns + "/height", 480)
        self.fps = rospy.get_param(ns + "/fps", 30)
        self.flip = rospy.get_param(ns + "/flip_method", 0)
        self.use_csi = rospy.get_param(ns + "/use_csi", True)
        self.v4l2_dev = rospy.get_param(ns + "/v4l2_device", "/dev/video0")
        topic = rospy.get_param(ns + "/topic", "/camera/image_raw")

        self.bridge = CvBridge()
        self.pub = rospy.Publisher(topic, Image, queue_size=1)

        self.cap = None
        self.open_camera()

        if self.cap is None or not self.cap.isOpened():
            rospy.logerr("No camera could be opened. Check connections and drivers.")
            raise RuntimeError("Camera open failed")

    def open_camera(self):
        """Try CSI first if enabled, otherwise USB, with fallback."""
        if self.use_csi:
            rospy.loginfo("Trying CSI camera...")
            pipeline = gstreamer_csi_pipeline(self.width, self.height, self.fps, self.flip)
            cap = cv2.VideoCapture(pipeline, cv2.CAP_GSTREAMER)
            if cap.isOpened():
                rospy.loginfo("CSI camera opened successfully")
                self.cap = cap
                return
            rospy.logwarn("CSI camera failed, falling back to USB (%s)" % self.v4l2_dev)

        # Try USB camera
        cap = cv2.VideoCapture(self.v4l2_dev)
        if cap.isOpened():
            cap.set(cv2.CAP_PROP_FRAME_WIDTH, self.width)
            cap.set(cv2.CAP_PROP_FRAME_HEIGHT, self.height)
            cap.set(cv2.CAP_PROP_FPS, self.fps)
            rospy.loginfo("USB camera opened successfully: %s" % self.v4l2_dev)
            self.cap = cap
        else:
            self.cap = None

    def spin(self):
        rate = rospy.Rate(self.fps)
        while not rospy.is_shutdown():
            ret, frame = self.cap.read()
            if not ret:
                rospy.logwarn_throttle(5.0, "Camera frame not received")
                continue
            msg = self.bridge.cv2_to_imgmsg(frame, encoding="bgr8")
            self.pub.publish(msg)
            rate.sleep()


if __name__ == "__main__":
    rospy.init_node("camera_node")
    CameraNode().spin()


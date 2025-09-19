#!/usr/bin/env python
# camera_node.py  (Python2 / ROS Melodic)
import rospy
import cv2
from sensor_msgs.msg import Image
from cv_bridge import CvBridge

def gstreamer_csi_pipeline(width, height, fps, flip):
    # build pipeline string for nvarguscamerasrc
    return ("nvarguscamerasrc ! "
            "video/x-raw(memory:NVMM), width=(int)%d, height=(int)%d, framerate=(fraction)%d/1 ! "
            "nvvidconv flip-method=%d ! "
            "video/x-raw, format=(string)BGRx ! "
            "videoconvert ! "
            "video/x-raw, format=(string)BGR ! appsink") % (width, height, fps, flip)

class CameraNode(object):
    def __init__(self):
        rospy.init_node('camera_node')
        ns = rospy.get_name()  # /camera_node
        # parameters (use private ~params via roslaunch)
        self.width = rospy.get_param('~width', 1280)
        self.height = rospy.get_param('~height', 720)
        self.fps = rospy.get_param('~fps', 30)
        self.flip = rospy.get_param('~flip_method', 0)
        self.use_csi = rospy.get_param('~use_csi', True)
        self.v4l2_device = rospy.get_param('~v4l2_device', '/dev/video0')
        topic = rospy.get_param('~topic', '/camera/image_raw')

        self.bridge = CvBridge()
        self.pub = rospy.Publisher(topic, Image, queue_size=1)

        if self.use_csi:
            pipeline = gstreamer_csi_pipeline(self.width, self.height, self.fps, self.flip)
            rospy.loginfo("Using CSI pipeline: %s", pipeline)
            self.cap = cv2.VideoCapture(pipeline, cv2.CAP_GSTREAMER)
        else:
            rospy.loginfo("Using V4L2 device: %s", self.v4l2_device)
            self.cap = cv2.VideoCapture(self.v4l2_device)
            self.cap.set(cv2.CAP_PROP_FRAME_WIDTH, self.width)
            self.cap.set(cv2.CAP_PROP_FRAME_HEIGHT, self.height)
            self.cap.set(cv2.CAP_PROP_FPS, self.fps)

        if not self.cap.isOpened():
            rospy.logerr("Camera open failed")
            raise RuntimeError("Camera open failed")
        rospy.loginfo("Camera opened OK")
        self.rate = rospy.Rate(self.fps)

    def spin(self):
        while not rospy.is_shutdown():
            ret, frame = self.cap.read()
            if not ret:
                rospy.logwarn("Camera frame not received")
                self.rate.sleep()
                continue
            img_msg = self.bridge.cv2_to_imgmsg(frame, encoding="bgr8")
            img_msg.header.stamp = rospy.Time.now()
            self.pub.publish(img_msg)
            self.rate.sleep()

if __name__ == "__main__":
    try:
        cn = CameraNode()
        cn.spin()
    except Exception as e:
        rospy.logfatal("camera_node failed: %s", e)


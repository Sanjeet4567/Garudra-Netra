#!/usr/bin/env python
# darknet_bridge.py  (Python2)
import rospy
from garudnetra.msg import Detection
try:
    from darknet_ros_msgs.msg import BoundingBoxes, BoundingBox
    HAVE_DARKNET_MSGS = True
except Exception:
    HAVE_DARKNET_MSGS = False
    rospy.logwarn("darknet_ros_msgs not available; darknet_bridge will fail if used")

class DarknetBridge(object):
    def __init__(self):
        rospy.init_node('darknet_bridge')
        self.in_topic = rospy.get_param('~in_topic', '/darknet_ros/bounding_boxes')
        self.pub = rospy.Publisher('/perception/detections', Detection, queue_size=10)
        rospy.Subscriber(self.in_topic, BoundingBoxes, self.cb_bbs)
        rospy.loginfo("darknet_bridge: listening %s", self.in_topic)

    def cb_bbs(self, msg):
        for bb in msg.bounding_boxes:
            d = Detection()
            d.class_name = bb.Class
            d.confidence = float(bb.probability)
            d.x_min = float(bb.xmin); d.y_min = float(bb.ymin)
            d.x_max = float(bb.xmax); d.y_max = float(bb.ymax)
            d.stamp = rospy.Time.now()
            self.pub.publish(d)

if __name__ == "__main__":
    if not HAVE_DARKNET_MSGS:
        rospy.logerr("darknet_ros_msgs not found  install darknet_ros and its message pkg")
    try:
        DarknetBridge()
        rospy.spin()
    except rospy.ROSInterruptException:
        pass


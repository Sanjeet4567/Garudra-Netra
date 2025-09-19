#!/usr/bin/env python2
import rospy
from drone_isr.msg import Target, MissionStatus

class MissionNode:
    def __init__(self):
        self.state = "SEARCHING"
        self.last_target_ts = None

        self.pub = rospy.Publisher("/mission/status", MissionStatus, queue_size=10)
        rospy.Subscriber("/detector/targets", Target, self.cb_target)

        rospy.Timer(rospy.Duration(0.5), self.timer)

    def cb_target(self, msg):
        self.last_target_ts = rospy.Time.now()
        if msg.confidence >= 0.7:
            self.state = "TRACKING"

    def timer(self, _):
        # if no detections for 5s, go back to searching
        if self.last_target_ts and (rospy.Time.now() - self.last_target_ts).to_sec() > 5.0:
            self.state = "SEARCHING"

        m = MissionStatus()
        m.state = self.state
        if self.state == "SEARCHING":
            m.detail = "Awaiting targets"
        else:
            m.detail = "Following best target"
        self.pub.publish(m)

if __name__ == "__main__":
    rospy.init_node("mission_node")
    MissionNode()
    rospy.spin()


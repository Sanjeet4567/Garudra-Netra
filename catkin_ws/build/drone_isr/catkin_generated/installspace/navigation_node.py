#!/usr/bin/env python2
import rospy
from geometry_msgs.msg import TwistStamped
from drone_isr.msg import Target

class NavigationNode:
    def __init__(self):
        self.cmd_pub = rospy.Publisher("/mavros/setpoint_velocity/cmd_vel", TwistStamped, queue_size=10)
        self.img_w = rospy.get_param("camera/width", 640)
        self.img_h = rospy.get_param("camera/height", 480)
        self.center_x = self.img_w / 2.0
        self.center_y = self.img_h / 2.0

        self.kp_yaw = 0.002   # proportional gain to yaw toward target
        self.kp_fwd = 0.001   # proportional gain to move forward based on box size

        self.last_cmd = rospy.Time.now()
        rospy.Subscriber("/detector/targets", Target, self.cb_target)

        # publish a neutral setpoint at 20Hz (PX4 offboard wants >2Hz)
        self.rate = rospy.Rate(20)
        rospy.Timer(rospy.Duration(0.05), self.keepalive)

    def cb_target(self, t):
        cx = t.x + t.w / 2.0
        cy = t.y + t.h / 2.0
        err_x = cx - self.center_x

        # simple heuristic: bigger box -> closer -> reduce forward speed
        size = float(t.w * t.h)
        fwd = 1.0 - min(size / (self.img_w * self.img_h * 0.25), 1.0)
        if fwd < 0.0:
            fwd = 0.0

        yaw = - self.kp_yaw * err_x
        vx = 0.5 * fwd * self.kp_fwd * (self.img_w * self.img_h)  # scale to something reasonable

        msg = TwistStamped()
        msg.header.stamp = rospy.Time.now()
        msg.twist.linear.x = vx
        msg.twist.angular.z = yaw
        self.cmd_pub.publish(msg)
        self.last_cmd = rospy.Time.now()

    def keepalive(self, _):
        # publish zero motion if no target updates to maintain offboard stream
        if (rospy.Time.now() - self.last_cmd).to_sec() > 0.2:
            msg = TwistStamped()
            msg.header.stamp = rospy.Time.now()
            self.cmd_pub.publish(msg)

if __name__ == "__main__":
    rospy.init_node("navigation_node")
    NavigationNode()
    rospy.spin()


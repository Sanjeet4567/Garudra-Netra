#!/usr/bin/env python3
import sys, termios, tty
import rospy
from geometry_msgs.msg import TwistStamped

help_txt = """
W/S: forward/back
A/D: yaw left/right
Q/E: strafe left/right (unused by PX4 in this mapping)
X:  stop
CTRL-C to quit
"""

def getch():
    fd = sys.stdin.fileno()
    old = termios.tcgetattr(fd)
    try:
        tty.setraw(fd)
        ch = sys.stdin.read(1)
    finally:
        termios.tcsetattr(fd, termios.TCSADRAIN, old)
    return ch

if __name__ == "__main__":
    rospy.init_node("keyboard_control")
    pub = rospy.Publisher("/mavros/setpoint_velocity/cmd_vel", TwistStamped, queue_size=10)
    rate = rospy.Rate(30)
    vx=vy=vw=0.0
    print(help_txt)
    try:
        while not rospy.is_shutdown():
            if sys.stdin in select.select([sys.stdin], [], [], 0)[0]:
                c = getch().lower()
                if c == 'w': vx += 0.1
                elif c == 's': vx -= 0.1
                elif c == 'a': vw += 0.1
                elif c == 'd': vw -= 0.1
                elif c == 'q': vy += 0.1
                elif c == 'e': vy -= 0.1
                elif c == 'x': vx=vy=vw=0.0
            msg = TwistStamped()
            msg.header.stamp = rospy.Time.now()
            msg.twist.linear.x = vx
            msg.twist.linear.y = vy
            msg.twist.angular.z = vw
            pub.publish(msg)
            rate.sleep()
    except KeyboardInterrupt:
        pass


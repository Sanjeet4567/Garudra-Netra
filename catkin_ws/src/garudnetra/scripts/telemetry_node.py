#!/usr/bin/env python
# telemetry_node.py (Python2)
import rospy
from garudnetra.msg import Telemetry
from sensor_msgs.msg import NavSatFix, BatteryState
from geometry_msgs.msg import PoseStamped, TwistStamped
try:
    from mavros_msgs.msg import State as MavState
    HAVE_MAVROS = True
except Exception:
    HAVE_MAVROS = False

import psutil

class TelemetryNode(object):
    def __init__(self):
        rospy.init_node('telemetry_node')
        self.pub = rospy.Publisher('/system/telemetry', Telemetry, queue_size=5)
        # subscribe to mavros topics if present
        rospy.Subscriber('/mavros/global_position/global', NavSatFix, self.cb_gps)
        rospy.Subscriber('/mavros/local_position/pose', PoseStamped, self.cb_pose)
        rospy.Subscriber('/mavros/local_position/velocity_local', TwistStamped, self.cb_vel)
        rospy.Subscriber('/mavros/battery', BatteryState, self.cb_batt)
        if HAVE_MAVROS:
            rospy.Subscriber('/mavros/state', MavState, self.cb_state)
        self.gps = None; self.pose = None; self.vel = None; self.batt = None; self.state = None
        self.timer = rospy.Timer(rospy.Duration(1.0), self.timer_cb)
        rospy.loginfo("Telemetry node started")

    def cb_gps(self, msg):
        self.gps = msg

    def cb_pose(self, msg):
        self.pose = msg

    def cb_vel(self, msg):
        self.vel = msg

    def cb_batt(self, msg):
        self.batt = msg

    def cb_state(self, msg):
        self.state = msg

    def get_cpu_temp(self):
        try:
            with open('/sys/class/thermal/thermal_zone0/temp') as f:
                t = int(f.read().strip())/1000.0
                return t
        except:
            try:
                temps = psutil.sensors_temperatures()
                for k in temps:
                    arr = temps[k]
                    if arr:
                        return arr[0].current
            except:
                return 0.0
        return 0.0

    def timer_cb(self, event):
        t = Telemetry()
        t.stamp = rospy.Time.now()
        if self.pose:
            # placeholders for roll/pitch/yaw; computing requires quaternion->Euler conversion
            t.roll = 0.0; t.pitch = 0.0; t.yaw = 0.0
        else:
            t.roll = t.pitch = t.yaw = 0.0
        if self.gps:
            t.latitude = self.gps.latitude; t.longitude = self.gps.longitude; t.altitude = self.gps.altitude
        else:
            t.latitude = t.longitude = t.altitude = 0.0
        if self.vel:
            t.vx = self.vel.twist.linear.x; t.vy = self.vel.twist.linear.y; t.vz = self.vel.twist.linear.z
        else:
            t.vx = t.vy = t.vz = 0.0
        if self.batt:
            t.battery_voltage = self.batt.voltage if self.batt.voltage is not None else 0.0
            t.battery_current = self.batt.current if self.batt.current is not None else 0.0
            t.battery_percentage = self.batt.percentage if self.batt.percentage is not None else 0.0
        else:
            t.battery_voltage = t.battery_current = t.battery_percentage = 0.0
        t.cpu_temperature = float(self.get_cpu_temp())
        t.comm_link_quality = 1.0
        t.comm_latency = 0.0
        t.flight_mode = self.state.mode if (self.state is not None and hasattr(self.state, 'mode')) else ""
        self.pub.publish(t)

if __name__ == "__main__":
    try:
        TelemetryNode()
        rospy.spin()
    except rospy.ROSInterruptException:
        pass


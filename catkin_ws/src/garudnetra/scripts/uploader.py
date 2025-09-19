#!/usr/bin/env python
# uploader.py  (Python2)
import rospy, json, threading, time, requests
from garudnetra.msg import Detection, Telemetry

try:
    import websocket
    HAVE_WS = True
except Exception:
    HAVE_WS = False

class Uploader(object):
    def __init__(self):
        rospy.init_node('uploader')
        self.http_endpoint = rospy.get_param('~gcs_http', 'http://10.2.10.34:5000/api/telemetry')
        self.ws_endpoint = rospy.get_param('~gcs_ws', 'ws://10.2.10.34:5000/ws')
        self.last_tele = None
        self.last_det = None
        rospy.Subscriber('/system/telemetry', Telemetry, self.cb_tele)
        rospy.Subscriber('/perception/tracks', Detection, self.cb_det)
        self.lock = threading.Lock()
        self.rate = rospy.Rate(1)
        self.ws = None
        if HAVE_WS and self.ws_endpoint:
            try:
                self.ws = websocket.WebSocket()
                self.ws.connect(self.ws_endpoint, timeout=2)
            except Exception as e:
                rospy.logwarn("WebSocket connect failed: %s", e)
                self.ws = None
        rospy.loginfo("Uploader started; HTTP=%s WS=%s", self.http_endpoint, self.ws_endpoint)

    def cb_tele(self, msg):
        with self.lock:
            self.last_tele = msg

    def cb_det(self, msg):
        with self.lock:
            self.last_det = msg

    def run(self):
        while not rospy.is_shutdown():
            payload = {}
            with self.lock:
                tele = self.last_tele
                det = self.last_det
            if tele:
                payload['telemetry'] = {
                    't': tele.stamp.to_sec(),
                    'lat': tele.latitude, 'lon': tele.longitude, 'alt': tele.altitude,
                    'battery_pct': tele.battery_percentage, 'cpu_temp': tele.cpu_temperature
                }
            if det:
                payload['detection'] = {
                    't': det.stamp.to_sec(),
                    'class': det.class_name, 'conf': det.confidence,
                    'bbox': [det.x_min, det.y_min, det.x_max, det.y_max]
                }
            if payload:
                # HTTP POST
                try:
                    requests.post(self.http_endpoint, json=payload, timeout=2.0)
                except Exception as e:
                    rospy.logwarn("HTTP upload failed: %s", e)
                # websocket send
                if self.ws:
                    try:
                        self.ws.send(json.dumps(payload))
                    except Exception as e:
                        rospy.logwarn("WS send failed: %s", e)
            try:
                self.rate.sleep()
            except rospy.ROSInterruptException:
                break

if __name__ == "__main__":
    try:
        u = Uploader()
        u.run()
    except rospy.ROSInterruptException:
        pass


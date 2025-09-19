#!/usr/bin/env python
# mission_logger.py  (Python2)
import rospy, os, json
from garudnetra.msg import Detection, Telemetry, MissionSummary
from datetime import datetime

class MissionLogger(object):
    def __init__(self):
        rospy.init_node('mission_logger')
        self.start = rospy.Time.now()
        self.detections = []
        self.telemetry = []
        self.errors = []
        self.logdir = rospy.get_param('~logdir', os.path.expanduser('~/garudnetra_logs'))
        if not os.path.exists(self.logdir):
            os.makedirs(self.logdir)
        rospy.Subscriber('/perception/tracks', Detection, self.cb_det)
        rospy.Subscriber('/system/telemetry', Telemetry, self.cb_tele)
        self.pub = rospy.Publisher('/mission/summary', MissionSummary, queue_size=1)
        rospy.on_shutdown(self.on_shutdown)
        rospy.loginfo("MissionLogger ready, writing logs to %s", self.logdir)

    def cb_det(self, msg):
        # store compact info
        self.detections.append({'class': msg.class_name, 'conf': msg.confidence, 'bbox':[msg.x_min, msg.y_min, msg.x_max, msg.y_max], 't': msg.stamp.to_sec()})

    def cb_tele(self, msg):
        self.telemetry.append({'t': msg.stamp.to_sec(), 'lat': msg.latitude, 'lon': msg.longitude, 'alt': msg.altitude})

    def on_shutdown(self):
        end = rospy.Time.now()
        duration = (end - self.start).to_sec()
        summary = {
            'mission_id': datetime.utcnow().strftime("%Y%m%dT%H%M%SZ"),
            'flight_time': duration,
            'area_covered': 0.0,
            'detections_count': len(self.detections),
            'detection_classes': list(set([d['class'] for d in self.detections])),
            'errors': len(self.errors)
        }
        fname = os.path.join(self.logdir, 'mission_%s.json' % summary['mission_id'])
        with open(fname, 'w') as f:
            json.dump(summary, f, indent=2)
        # full logs
        with open(fname.replace('.json', '_detections.json'), 'w') as fd:
            json.dump(self.detections, fd)
        with open(fname.replace('.json', '_telemetry.json'), 'w') as ft:
            json.dump(self.telemetry, ft)
        rospy.loginfo("Mission summary written: %s", fname)
        # publish a MissionSummary message
        msg = MissionSummary()
        msg.flight_time = float(summary['flight_time'])
        msg.area_covered = float(summary['area_covered'])
        msg.detections_count = int(summary['detections_count'])
        msg.errors = int(summary['errors'])
        msg.detection_classes = summary['detection_classes']
        msg.summary_report_path = fname
        msg.generated_at = rospy.Time.now()
        self.pub.publish(msg)

if __name__ == "__main__":
    try:
        MissionLogger()
        rospy.spin()
    except rospy.ROSInterruptException:
        pass


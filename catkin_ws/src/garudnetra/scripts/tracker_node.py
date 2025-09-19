#!/usr/bin/env python
# tracker_node.py  (Python2)
import rospy
from garudnetra.msg import Detection
from std_msgs.msg import Header
from garudnetra.msg import Detection as DetectionMsg
from garudnetra.msg import Detection as Dummy
from garudnetra.msg import Detection
from garudnetra.msg import MissionSummary
from garudnetra.msg import Telemetry
from garudnetra.msg import Detection
from garudnetra.msg import Telemetry
from garudnetra.msg import MissionSummary
from garudnetra.msg import Detection
from garudnetra.msg import Telemetry
from garudnetra.msg import Detection
# above duplicates are harmless, but we only need Detection message
# simple iou helper:
def iou(boxA, boxB):
    ax1,ay1,ax2,ay2 = boxA
    bx1,by1,bx2,by2 = boxB
    xA = max(ax1, bx1)
    yA = max(ay1, by1)
    xB = min(ax2, bx2)
    yB = min(ay2, by2)
    interW = max(0, xB - xA)
    interH = max(0, yB - yA)
    inter = interW * interH
    areaA = max(0, ax2-ax1) * max(0, ay2-ay1)
    areaB = max(0, bx2-bx1) * max(0, by2-by1)
    union = areaA + areaB - inter
    if union <= 0:
        return 0.0
    return float(inter) / float(union)

class TrackerNode(object):
    def __init__(self):
        rospy.init_node('tracker_node')
        self.sub = rospy.Subscriber('/perception/detections', Detection, self.cb_det)
        self.pub = rospy.Publisher('/perception/tracks', Detection, queue_size=10)
        self.tracks = {} # id -> (box, last_seen)
        self.next_id = 1
        self.max_age = rospy.Duration(2.0)
        rospy.loginfo("Tracker started")

    def cb_det(self, msg):
        # incoming single detection; to support batched detections, you'd adapt
        box = (msg.x_min, msg.y_min, msg.x_max, msg.y_max)
        # find best matching track
        best_tid = None
        best_iou = 0.0
        for tid, (tbox, last_seen) in self.tracks.items():
            val = iou(box, tbox)
            if val > best_iou and val > 0.2:
                best_iou = val
                best_tid = tid
        if best_tid is not None:
            self.tracks[best_tid] = (box, rospy.Time.now())
            msg_out = msg
            msg_out.class_name = msg.class_name
            # attach id as part of class_name (cheap) or extend message (we did not define id)
            # For now we encode id in class_name prefix for demo
            msg_out.class_name = ("%s|id=%d" % (msg.class_name, best_tid))
            self.pub.publish(msg_out)
        else:
            tid = self.next_id; self.next_id += 1
            self.tracks[tid] = (box, rospy.Time.now())
            msg_out = msg
            msg_out.class_name = ("%s|id=%d" % (msg.class_name, tid))
            self.pub.publish(msg_out)
        # cleanup
        now = rospy.Time.now()
        remove = []
        for tid, (tbox, last_seen) in self.tracks.items():
            if (now - last_seen) > self.max_age:
                remove.append(tid)
        for tid in remove:
            del self.tracks[tid]

if __name__ == "__main__":
    try:
        TrackerNode()
        rospy.spin()
    except rospy.ROSInterruptException:
        pass


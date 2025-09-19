;; Auto-generated. Do not edit!


(when (boundp 'drone_isr::MissionStatus)
  (if (not (find-package "DRONE_ISR"))
    (make-package "DRONE_ISR"))
  (shadow 'MissionStatus (find-package "DRONE_ISR")))
(unless (find-package "DRONE_ISR::MISSIONSTATUS")
  (make-package "DRONE_ISR::MISSIONSTATUS"))

(in-package "ROS")
;;//! \htmlinclude MissionStatus.msg.html


(defclass drone_isr::MissionStatus
  :super ros::object
  :slots (_state _detail ))

(defmethod drone_isr::MissionStatus
  (:init
   (&key
    ((:state __state) "")
    ((:detail __detail) "")
    )
   (send-super :init)
   (setq _state (string __state))
   (setq _detail (string __detail))
   self)
  (:state
   (&optional __state)
   (if __state (setq _state __state)) _state)
  (:detail
   (&optional __detail)
   (if __detail (setq _detail __detail)) _detail)
  (:serialization-length
   ()
   (+
    ;; string _state
    4 (length _state)
    ;; string _detail
    4 (length _detail)
    ))
  (:serialize
   (&optional strm)
   (let ((s (if strm strm
              (make-string-output-stream (send self :serialization-length)))))
     ;; string _state
       (write-long (length _state) s) (princ _state s)
     ;; string _detail
       (write-long (length _detail) s) (princ _detail s)
     ;;
     (if (null strm) (get-output-stream-string s))))
  (:deserialize
   (buf &optional (ptr- 0))
   ;; string _state
     (let (n) (setq n (sys::peek buf ptr- :integer)) (incf ptr- 4) (setq _state (subseq buf ptr- (+ ptr- n))) (incf ptr- n))
   ;; string _detail
     (let (n) (setq n (sys::peek buf ptr- :integer)) (incf ptr- 4) (setq _detail (subseq buf ptr- (+ ptr- n))) (incf ptr- n))
   ;;
   self)
  )

(setf (get drone_isr::MissionStatus :md5sum-) "7e7249a12554a88603197d2e174e26d4")
(setf (get drone_isr::MissionStatus :datatype-) "drone_isr/MissionStatus")
(setf (get drone_isr::MissionStatus :definition-)
      "# Simple mission-state heartbeat
string state      # e.g., IDLE, SEARCHING, TRACKING, RTL
string detail     # free-form info


")



(provide :drone_isr/MissionStatus "7e7249a12554a88603197d2e174e26d4")



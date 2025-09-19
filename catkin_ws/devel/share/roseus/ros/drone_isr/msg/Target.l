;; Auto-generated. Do not edit!


(when (boundp 'drone_isr::Target)
  (if (not (find-package "DRONE_ISR"))
    (make-package "DRONE_ISR"))
  (shadow 'Target (find-package "DRONE_ISR")))
(unless (find-package "DRONE_ISR::TARGET")
  (make-package "DRONE_ISR::TARGET"))

(in-package "ROS")
;;//! \htmlinclude Target.msg.html


(defclass drone_isr::Target
  :super ros::object
  :slots (_class_id _confidence _x _y _w _h ))

(defmethod drone_isr::Target
  (:init
   (&key
    ((:class_id __class_id) "")
    ((:confidence __confidence) 0.0)
    ((:x __x) 0)
    ((:y __y) 0)
    ((:w __w) 0)
    ((:h __h) 0)
    )
   (send-super :init)
   (setq _class_id (string __class_id))
   (setq _confidence (float __confidence))
   (setq _x (round __x))
   (setq _y (round __y))
   (setq _w (round __w))
   (setq _h (round __h))
   self)
  (:class_id
   (&optional __class_id)
   (if __class_id (setq _class_id __class_id)) _class_id)
  (:confidence
   (&optional __confidence)
   (if __confidence (setq _confidence __confidence)) _confidence)
  (:x
   (&optional __x)
   (if __x (setq _x __x)) _x)
  (:y
   (&optional __y)
   (if __y (setq _y __y)) _y)
  (:w
   (&optional __w)
   (if __w (setq _w __w)) _w)
  (:h
   (&optional __h)
   (if __h (setq _h __h)) _h)
  (:serialization-length
   ()
   (+
    ;; string _class_id
    4 (length _class_id)
    ;; float32 _confidence
    4
    ;; int32 _x
    4
    ;; int32 _y
    4
    ;; int32 _w
    4
    ;; int32 _h
    4
    ))
  (:serialize
   (&optional strm)
   (let ((s (if strm strm
              (make-string-output-stream (send self :serialization-length)))))
     ;; string _class_id
       (write-long (length _class_id) s) (princ _class_id s)
     ;; float32 _confidence
       (sys::poke _confidence (send s :buffer) (send s :count) :float) (incf (stream-count s) 4)
     ;; int32 _x
       (write-long _x s)
     ;; int32 _y
       (write-long _y s)
     ;; int32 _w
       (write-long _w s)
     ;; int32 _h
       (write-long _h s)
     ;;
     (if (null strm) (get-output-stream-string s))))
  (:deserialize
   (buf &optional (ptr- 0))
   ;; string _class_id
     (let (n) (setq n (sys::peek buf ptr- :integer)) (incf ptr- 4) (setq _class_id (subseq buf ptr- (+ ptr- n))) (incf ptr- n))
   ;; float32 _confidence
     (setq _confidence (sys::peek buf ptr- :float)) (incf ptr- 4)
   ;; int32 _x
     (setq _x (sys::peek buf ptr- :integer)) (incf ptr- 4)
   ;; int32 _y
     (setq _y (sys::peek buf ptr- :integer)) (incf ptr- 4)
   ;; int32 _w
     (setq _w (sys::peek buf ptr- :integer)) (incf ptr- 4)
   ;; int32 _h
     (setq _h (sys::peek buf ptr- :integer)) (incf ptr- 4)
   ;;
   self)
  )

(setf (get drone_isr::Target :md5sum-) "2d3f9848d0e3badd46c6fb29943df601")
(setf (get drone_isr::Target :datatype-) "drone_isr/Target")
(setf (get drone_isr::Target :definition-)
      "# Detection result for a single target
string class_id
float32 confidence
int32 x
int32 y
int32 w
int32 h


")



(provide :drone_isr/Target "2d3f9848d0e3badd46c6fb29943df601")



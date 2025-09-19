;; Auto-generated. Do not edit!


(when (boundp 'garudnetra::Detection)
  (if (not (find-package "GARUDNETRA"))
    (make-package "GARUDNETRA"))
  (shadow 'Detection (find-package "GARUDNETRA")))
(unless (find-package "GARUDNETRA::DETECTION")
  (make-package "GARUDNETRA::DETECTION"))

(in-package "ROS")
;;//! \htmlinclude Detection.msg.html


(defclass garudnetra::Detection
  :super ros::object
  :slots (_class_name _confidence _x_min _y_min _x_max _y_max _stamp ))

(defmethod garudnetra::Detection
  (:init
   (&key
    ((:class_name __class_name) "")
    ((:confidence __confidence) 0.0)
    ((:x_min __x_min) 0.0)
    ((:y_min __y_min) 0.0)
    ((:x_max __x_max) 0.0)
    ((:y_max __y_max) 0.0)
    ((:stamp __stamp) (instance ros::time :init))
    )
   (send-super :init)
   (setq _class_name (string __class_name))
   (setq _confidence (float __confidence))
   (setq _x_min (float __x_min))
   (setq _y_min (float __y_min))
   (setq _x_max (float __x_max))
   (setq _y_max (float __y_max))
   (setq _stamp __stamp)
   self)
  (:class_name
   (&optional __class_name)
   (if __class_name (setq _class_name __class_name)) _class_name)
  (:confidence
   (&optional __confidence)
   (if __confidence (setq _confidence __confidence)) _confidence)
  (:x_min
   (&optional __x_min)
   (if __x_min (setq _x_min __x_min)) _x_min)
  (:y_min
   (&optional __y_min)
   (if __y_min (setq _y_min __y_min)) _y_min)
  (:x_max
   (&optional __x_max)
   (if __x_max (setq _x_max __x_max)) _x_max)
  (:y_max
   (&optional __y_max)
   (if __y_max (setq _y_max __y_max)) _y_max)
  (:stamp
   (&optional __stamp)
   (if __stamp (setq _stamp __stamp)) _stamp)
  (:serialization-length
   ()
   (+
    ;; string _class_name
    4 (length _class_name)
    ;; float32 _confidence
    4
    ;; float32 _x_min
    4
    ;; float32 _y_min
    4
    ;; float32 _x_max
    4
    ;; float32 _y_max
    4
    ;; time _stamp
    8
    ))
  (:serialize
   (&optional strm)
   (let ((s (if strm strm
              (make-string-output-stream (send self :serialization-length)))))
     ;; string _class_name
       (write-long (length _class_name) s) (princ _class_name s)
     ;; float32 _confidence
       (sys::poke _confidence (send s :buffer) (send s :count) :float) (incf (stream-count s) 4)
     ;; float32 _x_min
       (sys::poke _x_min (send s :buffer) (send s :count) :float) (incf (stream-count s) 4)
     ;; float32 _y_min
       (sys::poke _y_min (send s :buffer) (send s :count) :float) (incf (stream-count s) 4)
     ;; float32 _x_max
       (sys::poke _x_max (send s :buffer) (send s :count) :float) (incf (stream-count s) 4)
     ;; float32 _y_max
       (sys::poke _y_max (send s :buffer) (send s :count) :float) (incf (stream-count s) 4)
     ;; time _stamp
       (write-long (send _stamp :sec) s) (write-long (send _stamp :nsec) s)
     ;;
     (if (null strm) (get-output-stream-string s))))
  (:deserialize
   (buf &optional (ptr- 0))
   ;; string _class_name
     (let (n) (setq n (sys::peek buf ptr- :integer)) (incf ptr- 4) (setq _class_name (subseq buf ptr- (+ ptr- n))) (incf ptr- n))
   ;; float32 _confidence
     (setq _confidence (sys::peek buf ptr- :float)) (incf ptr- 4)
   ;; float32 _x_min
     (setq _x_min (sys::peek buf ptr- :float)) (incf ptr- 4)
   ;; float32 _y_min
     (setq _y_min (sys::peek buf ptr- :float)) (incf ptr- 4)
   ;; float32 _x_max
     (setq _x_max (sys::peek buf ptr- :float)) (incf ptr- 4)
   ;; float32 _y_max
     (setq _y_max (sys::peek buf ptr- :float)) (incf ptr- 4)
   ;; time _stamp
     (send _stamp :sec (sys::peek buf ptr- :integer)) (incf ptr- 4)  (send _stamp :nsec (sys::peek buf ptr- :integer)) (incf ptr- 4)
   ;;
   self)
  )

(setf (get garudnetra::Detection :md5sum-) "bf6c83c440f3747ba43f753540cd5f9f")
(setf (get garudnetra::Detection :datatype-) "garudnetra/Detection")
(setf (get garudnetra::Detection :definition-)
      "string class_name
float32 confidence
float32 x_min
float32 y_min
float32 x_max
float32 y_max
time stamp


")



(provide :garudnetra/Detection "bf6c83c440f3747ba43f753540cd5f9f")



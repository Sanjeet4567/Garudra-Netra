;; Auto-generated. Do not edit!


(when (boundp 'garudnetra::BoundingBox)
  (if (not (find-package "GARUDNETRA"))
    (make-package "GARUDNETRA"))
  (shadow 'BoundingBox (find-package "GARUDNETRA")))
(unless (find-package "GARUDNETRA::BOUNDINGBOX")
  (make-package "GARUDNETRA::BOUNDINGBOX"))

(in-package "ROS")
;;//! \htmlinclude BoundingBox.msg.html


(defclass garudnetra::BoundingBox
  :super ros::object
  :slots (_Class _confidence _x _y _width _height ))

(defmethod garudnetra::BoundingBox
  (:init
   (&key
    ((:Class __Class) 0)
    ((:confidence __confidence) 0.0)
    ((:x __x) 0.0)
    ((:y __y) 0.0)
    ((:width __width) 0.0)
    ((:height __height) 0.0)
    )
   (send-super :init)
   (setq _Class (round __Class))
   (setq _confidence (float __confidence))
   (setq _x (float __x))
   (setq _y (float __y))
   (setq _width (float __width))
   (setq _height (float __height))
   self)
  (:Class
   (&optional __Class)
   (if __Class (setq _Class __Class)) _Class)
  (:confidence
   (&optional __confidence)
   (if __confidence (setq _confidence __confidence)) _confidence)
  (:x
   (&optional __x)
   (if __x (setq _x __x)) _x)
  (:y
   (&optional __y)
   (if __y (setq _y __y)) _y)
  (:width
   (&optional __width)
   (if __width (setq _width __width)) _width)
  (:height
   (&optional __height)
   (if __height (setq _height __height)) _height)
  (:serialization-length
   ()
   (+
    ;; int32 _Class
    4
    ;; float32 _confidence
    4
    ;; float32 _x
    4
    ;; float32 _y
    4
    ;; float32 _width
    4
    ;; float32 _height
    4
    ))
  (:serialize
   (&optional strm)
   (let ((s (if strm strm
              (make-string-output-stream (send self :serialization-length)))))
     ;; int32 _Class
       (write-long _Class s)
     ;; float32 _confidence
       (sys::poke _confidence (send s :buffer) (send s :count) :float) (incf (stream-count s) 4)
     ;; float32 _x
       (sys::poke _x (send s :buffer) (send s :count) :float) (incf (stream-count s) 4)
     ;; float32 _y
       (sys::poke _y (send s :buffer) (send s :count) :float) (incf (stream-count s) 4)
     ;; float32 _width
       (sys::poke _width (send s :buffer) (send s :count) :float) (incf (stream-count s) 4)
     ;; float32 _height
       (sys::poke _height (send s :buffer) (send s :count) :float) (incf (stream-count s) 4)
     ;;
     (if (null strm) (get-output-stream-string s))))
  (:deserialize
   (buf &optional (ptr- 0))
   ;; int32 _Class
     (setq _Class (sys::peek buf ptr- :integer)) (incf ptr- 4)
   ;; float32 _confidence
     (setq _confidence (sys::peek buf ptr- :float)) (incf ptr- 4)
   ;; float32 _x
     (setq _x (sys::peek buf ptr- :float)) (incf ptr- 4)
   ;; float32 _y
     (setq _y (sys::peek buf ptr- :float)) (incf ptr- 4)
   ;; float32 _width
     (setq _width (sys::peek buf ptr- :float)) (incf ptr- 4)
   ;; float32 _height
     (setq _height (sys::peek buf ptr- :float)) (incf ptr- 4)
   ;;
   self)
  )

(setf (get garudnetra::BoundingBox :md5sum-) "c415929d569482401e7093cc97e03c12")
(setf (get garudnetra::BoundingBox :datatype-) "garudnetra/BoundingBox")
(setf (get garudnetra::BoundingBox :definition-)
      "int32 Class
float32 confidence
float32 x
float32 y
float32 width
float32 height

")



(provide :garudnetra/BoundingBox "c415929d569482401e7093cc97e03c12")



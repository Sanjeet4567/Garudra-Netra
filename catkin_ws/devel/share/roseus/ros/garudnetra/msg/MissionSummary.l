;; Auto-generated. Do not edit!


(when (boundp 'garudnetra::MissionSummary)
  (if (not (find-package "GARUDNETRA"))
    (make-package "GARUDNETRA"))
  (shadow 'MissionSummary (find-package "GARUDNETRA")))
(unless (find-package "GARUDNETRA::MISSIONSUMMARY")
  (make-package "GARUDNETRA::MISSIONSUMMARY"))

(in-package "ROS")
;;//! \htmlinclude MissionSummary.msg.html


(defclass garudnetra::MissionSummary
  :super ros::object
  :slots (_flight_time _area_covered _detections_count _errors _detection_classes _summary_report_path _generated_at ))

(defmethod garudnetra::MissionSummary
  (:init
   (&key
    ((:flight_time __flight_time) 0.0)
    ((:area_covered __area_covered) 0.0)
    ((:detections_count __detections_count) 0)
    ((:errors __errors) 0)
    ((:detection_classes __detection_classes) (let (r) (dotimes (i 0) (push "" r)) r))
    ((:summary_report_path __summary_report_path) "")
    ((:generated_at __generated_at) (instance ros::time :init))
    )
   (send-super :init)
   (setq _flight_time (float __flight_time))
   (setq _area_covered (float __area_covered))
   (setq _detections_count (round __detections_count))
   (setq _errors (round __errors))
   (setq _detection_classes __detection_classes)
   (setq _summary_report_path (string __summary_report_path))
   (setq _generated_at __generated_at)
   self)
  (:flight_time
   (&optional __flight_time)
   (if __flight_time (setq _flight_time __flight_time)) _flight_time)
  (:area_covered
   (&optional __area_covered)
   (if __area_covered (setq _area_covered __area_covered)) _area_covered)
  (:detections_count
   (&optional __detections_count)
   (if __detections_count (setq _detections_count __detections_count)) _detections_count)
  (:errors
   (&optional __errors)
   (if __errors (setq _errors __errors)) _errors)
  (:detection_classes
   (&optional __detection_classes)
   (if __detection_classes (setq _detection_classes __detection_classes)) _detection_classes)
  (:summary_report_path
   (&optional __summary_report_path)
   (if __summary_report_path (setq _summary_report_path __summary_report_path)) _summary_report_path)
  (:generated_at
   (&optional __generated_at)
   (if __generated_at (setq _generated_at __generated_at)) _generated_at)
  (:serialization-length
   ()
   (+
    ;; float32 _flight_time
    4
    ;; float32 _area_covered
    4
    ;; int32 _detections_count
    4
    ;; int32 _errors
    4
    ;; string[] _detection_classes
    (apply #'+ (mapcar #'(lambda (x) (+ 4 (length x))) _detection_classes)) 4
    ;; string _summary_report_path
    4 (length _summary_report_path)
    ;; time _generated_at
    8
    ))
  (:serialize
   (&optional strm)
   (let ((s (if strm strm
              (make-string-output-stream (send self :serialization-length)))))
     ;; float32 _flight_time
       (sys::poke _flight_time (send s :buffer) (send s :count) :float) (incf (stream-count s) 4)
     ;; float32 _area_covered
       (sys::poke _area_covered (send s :buffer) (send s :count) :float) (incf (stream-count s) 4)
     ;; int32 _detections_count
       (write-long _detections_count s)
     ;; int32 _errors
       (write-long _errors s)
     ;; string[] _detection_classes
     (write-long (length _detection_classes) s)
     (dolist (elem _detection_classes)
       (write-long (length elem) s) (princ elem s)
       )
     ;; string _summary_report_path
       (write-long (length _summary_report_path) s) (princ _summary_report_path s)
     ;; time _generated_at
       (write-long (send _generated_at :sec) s) (write-long (send _generated_at :nsec) s)
     ;;
     (if (null strm) (get-output-stream-string s))))
  (:deserialize
   (buf &optional (ptr- 0))
   ;; float32 _flight_time
     (setq _flight_time (sys::peek buf ptr- :float)) (incf ptr- 4)
   ;; float32 _area_covered
     (setq _area_covered (sys::peek buf ptr- :float)) (incf ptr- 4)
   ;; int32 _detections_count
     (setq _detections_count (sys::peek buf ptr- :integer)) (incf ptr- 4)
   ;; int32 _errors
     (setq _errors (sys::peek buf ptr- :integer)) (incf ptr- 4)
   ;; string[] _detection_classes
   (let (n)
     (setq n (sys::peek buf ptr- :integer)) (incf ptr- 4)
     (setq _detection_classes (make-list n))
     (dotimes (i n)
     (let (n) (setq n (sys::peek buf ptr- :integer)) (incf ptr- 4) (setf (elt _detection_classes i) (subseq buf ptr- (+ ptr- n))) (incf ptr- n))
     ))
   ;; string _summary_report_path
     (let (n) (setq n (sys::peek buf ptr- :integer)) (incf ptr- 4) (setq _summary_report_path (subseq buf ptr- (+ ptr- n))) (incf ptr- n))
   ;; time _generated_at
     (send _generated_at :sec (sys::peek buf ptr- :integer)) (incf ptr- 4)  (send _generated_at :nsec (sys::peek buf ptr- :integer)) (incf ptr- 4)
   ;;
   self)
  )

(setf (get garudnetra::MissionSummary :md5sum-) "0ae077c7248f1c3fc270daee19f56d77")
(setf (get garudnetra::MissionSummary :datatype-) "garudnetra/MissionSummary")
(setf (get garudnetra::MissionSummary :definition-)
      "float32 flight_time
float32 area_covered
int32 detections_count
int32 errors
string[] detection_classes
string summary_report_path
time generated_at


")



(provide :garudnetra/MissionSummary "0ae077c7248f1c3fc270daee19f56d77")



;; Auto-generated. Do not edit!


(when (boundp 'garudnetra::Telemetry)
  (if (not (find-package "GARUDNETRA"))
    (make-package "GARUDNETRA"))
  (shadow 'Telemetry (find-package "GARUDNETRA")))
(unless (find-package "GARUDNETRA::TELEMETRY")
  (make-package "GARUDNETRA::TELEMETRY"))

(in-package "ROS")
;;//! \htmlinclude Telemetry.msg.html


(defclass garudnetra::Telemetry
  :super ros::object
  :slots (_roll _pitch _yaw _latitude _longitude _altitude _vx _vy _vz _battery_voltage _battery_current _battery_percentage _cpu_temperature _comm_link_quality _comm_latency _flight_mode _stamp ))

(defmethod garudnetra::Telemetry
  (:init
   (&key
    ((:roll __roll) 0.0)
    ((:pitch __pitch) 0.0)
    ((:yaw __yaw) 0.0)
    ((:latitude __latitude) 0.0)
    ((:longitude __longitude) 0.0)
    ((:altitude __altitude) 0.0)
    ((:vx __vx) 0.0)
    ((:vy __vy) 0.0)
    ((:vz __vz) 0.0)
    ((:battery_voltage __battery_voltage) 0.0)
    ((:battery_current __battery_current) 0.0)
    ((:battery_percentage __battery_percentage) 0.0)
    ((:cpu_temperature __cpu_temperature) 0.0)
    ((:comm_link_quality __comm_link_quality) 0.0)
    ((:comm_latency __comm_latency) 0.0)
    ((:flight_mode __flight_mode) "")
    ((:stamp __stamp) (instance ros::time :init))
    )
   (send-super :init)
   (setq _roll (float __roll))
   (setq _pitch (float __pitch))
   (setq _yaw (float __yaw))
   (setq _latitude (float __latitude))
   (setq _longitude (float __longitude))
   (setq _altitude (float __altitude))
   (setq _vx (float __vx))
   (setq _vy (float __vy))
   (setq _vz (float __vz))
   (setq _battery_voltage (float __battery_voltage))
   (setq _battery_current (float __battery_current))
   (setq _battery_percentage (float __battery_percentage))
   (setq _cpu_temperature (float __cpu_temperature))
   (setq _comm_link_quality (float __comm_link_quality))
   (setq _comm_latency (float __comm_latency))
   (setq _flight_mode (string __flight_mode))
   (setq _stamp __stamp)
   self)
  (:roll
   (&optional __roll)
   (if __roll (setq _roll __roll)) _roll)
  (:pitch
   (&optional __pitch)
   (if __pitch (setq _pitch __pitch)) _pitch)
  (:yaw
   (&optional __yaw)
   (if __yaw (setq _yaw __yaw)) _yaw)
  (:latitude
   (&optional __latitude)
   (if __latitude (setq _latitude __latitude)) _latitude)
  (:longitude
   (&optional __longitude)
   (if __longitude (setq _longitude __longitude)) _longitude)
  (:altitude
   (&optional __altitude)
   (if __altitude (setq _altitude __altitude)) _altitude)
  (:vx
   (&optional __vx)
   (if __vx (setq _vx __vx)) _vx)
  (:vy
   (&optional __vy)
   (if __vy (setq _vy __vy)) _vy)
  (:vz
   (&optional __vz)
   (if __vz (setq _vz __vz)) _vz)
  (:battery_voltage
   (&optional __battery_voltage)
   (if __battery_voltage (setq _battery_voltage __battery_voltage)) _battery_voltage)
  (:battery_current
   (&optional __battery_current)
   (if __battery_current (setq _battery_current __battery_current)) _battery_current)
  (:battery_percentage
   (&optional __battery_percentage)
   (if __battery_percentage (setq _battery_percentage __battery_percentage)) _battery_percentage)
  (:cpu_temperature
   (&optional __cpu_temperature)
   (if __cpu_temperature (setq _cpu_temperature __cpu_temperature)) _cpu_temperature)
  (:comm_link_quality
   (&optional __comm_link_quality)
   (if __comm_link_quality (setq _comm_link_quality __comm_link_quality)) _comm_link_quality)
  (:comm_latency
   (&optional __comm_latency)
   (if __comm_latency (setq _comm_latency __comm_latency)) _comm_latency)
  (:flight_mode
   (&optional __flight_mode)
   (if __flight_mode (setq _flight_mode __flight_mode)) _flight_mode)
  (:stamp
   (&optional __stamp)
   (if __stamp (setq _stamp __stamp)) _stamp)
  (:serialization-length
   ()
   (+
    ;; float32 _roll
    4
    ;; float32 _pitch
    4
    ;; float32 _yaw
    4
    ;; float32 _latitude
    4
    ;; float32 _longitude
    4
    ;; float32 _altitude
    4
    ;; float32 _vx
    4
    ;; float32 _vy
    4
    ;; float32 _vz
    4
    ;; float32 _battery_voltage
    4
    ;; float32 _battery_current
    4
    ;; float32 _battery_percentage
    4
    ;; float32 _cpu_temperature
    4
    ;; float32 _comm_link_quality
    4
    ;; float32 _comm_latency
    4
    ;; string _flight_mode
    4 (length _flight_mode)
    ;; time _stamp
    8
    ))
  (:serialize
   (&optional strm)
   (let ((s (if strm strm
              (make-string-output-stream (send self :serialization-length)))))
     ;; float32 _roll
       (sys::poke _roll (send s :buffer) (send s :count) :float) (incf (stream-count s) 4)
     ;; float32 _pitch
       (sys::poke _pitch (send s :buffer) (send s :count) :float) (incf (stream-count s) 4)
     ;; float32 _yaw
       (sys::poke _yaw (send s :buffer) (send s :count) :float) (incf (stream-count s) 4)
     ;; float32 _latitude
       (sys::poke _latitude (send s :buffer) (send s :count) :float) (incf (stream-count s) 4)
     ;; float32 _longitude
       (sys::poke _longitude (send s :buffer) (send s :count) :float) (incf (stream-count s) 4)
     ;; float32 _altitude
       (sys::poke _altitude (send s :buffer) (send s :count) :float) (incf (stream-count s) 4)
     ;; float32 _vx
       (sys::poke _vx (send s :buffer) (send s :count) :float) (incf (stream-count s) 4)
     ;; float32 _vy
       (sys::poke _vy (send s :buffer) (send s :count) :float) (incf (stream-count s) 4)
     ;; float32 _vz
       (sys::poke _vz (send s :buffer) (send s :count) :float) (incf (stream-count s) 4)
     ;; float32 _battery_voltage
       (sys::poke _battery_voltage (send s :buffer) (send s :count) :float) (incf (stream-count s) 4)
     ;; float32 _battery_current
       (sys::poke _battery_current (send s :buffer) (send s :count) :float) (incf (stream-count s) 4)
     ;; float32 _battery_percentage
       (sys::poke _battery_percentage (send s :buffer) (send s :count) :float) (incf (stream-count s) 4)
     ;; float32 _cpu_temperature
       (sys::poke _cpu_temperature (send s :buffer) (send s :count) :float) (incf (stream-count s) 4)
     ;; float32 _comm_link_quality
       (sys::poke _comm_link_quality (send s :buffer) (send s :count) :float) (incf (stream-count s) 4)
     ;; float32 _comm_latency
       (sys::poke _comm_latency (send s :buffer) (send s :count) :float) (incf (stream-count s) 4)
     ;; string _flight_mode
       (write-long (length _flight_mode) s) (princ _flight_mode s)
     ;; time _stamp
       (write-long (send _stamp :sec) s) (write-long (send _stamp :nsec) s)
     ;;
     (if (null strm) (get-output-stream-string s))))
  (:deserialize
   (buf &optional (ptr- 0))
   ;; float32 _roll
     (setq _roll (sys::peek buf ptr- :float)) (incf ptr- 4)
   ;; float32 _pitch
     (setq _pitch (sys::peek buf ptr- :float)) (incf ptr- 4)
   ;; float32 _yaw
     (setq _yaw (sys::peek buf ptr- :float)) (incf ptr- 4)
   ;; float32 _latitude
     (setq _latitude (sys::peek buf ptr- :float)) (incf ptr- 4)
   ;; float32 _longitude
     (setq _longitude (sys::peek buf ptr- :float)) (incf ptr- 4)
   ;; float32 _altitude
     (setq _altitude (sys::peek buf ptr- :float)) (incf ptr- 4)
   ;; float32 _vx
     (setq _vx (sys::peek buf ptr- :float)) (incf ptr- 4)
   ;; float32 _vy
     (setq _vy (sys::peek buf ptr- :float)) (incf ptr- 4)
   ;; float32 _vz
     (setq _vz (sys::peek buf ptr- :float)) (incf ptr- 4)
   ;; float32 _battery_voltage
     (setq _battery_voltage (sys::peek buf ptr- :float)) (incf ptr- 4)
   ;; float32 _battery_current
     (setq _battery_current (sys::peek buf ptr- :float)) (incf ptr- 4)
   ;; float32 _battery_percentage
     (setq _battery_percentage (sys::peek buf ptr- :float)) (incf ptr- 4)
   ;; float32 _cpu_temperature
     (setq _cpu_temperature (sys::peek buf ptr- :float)) (incf ptr- 4)
   ;; float32 _comm_link_quality
     (setq _comm_link_quality (sys::peek buf ptr- :float)) (incf ptr- 4)
   ;; float32 _comm_latency
     (setq _comm_latency (sys::peek buf ptr- :float)) (incf ptr- 4)
   ;; string _flight_mode
     (let (n) (setq n (sys::peek buf ptr- :integer)) (incf ptr- 4) (setq _flight_mode (subseq buf ptr- (+ ptr- n))) (incf ptr- n))
   ;; time _stamp
     (send _stamp :sec (sys::peek buf ptr- :integer)) (incf ptr- 4)  (send _stamp :nsec (sys::peek buf ptr- :integer)) (incf ptr- 4)
   ;;
   self)
  )

(setf (get garudnetra::Telemetry :md5sum-) "3ad810a38e961c16d27a93fc09e4ffb7")
(setf (get garudnetra::Telemetry :datatype-) "garudnetra/Telemetry")
(setf (get garudnetra::Telemetry :definition-)
      "float32 roll
float32 pitch
float32 yaw
float32 latitude
float32 longitude
float32 altitude
float32 vx
float32 vy
float32 vz
float32 battery_voltage
float32 battery_current
float32 battery_percentage
float32 cpu_temperature
float32 comm_link_quality
float32 comm_latency
string flight_mode
time stamp


")



(provide :garudnetra/Telemetry "3ad810a38e961c16d27a93fc09e4ffb7")



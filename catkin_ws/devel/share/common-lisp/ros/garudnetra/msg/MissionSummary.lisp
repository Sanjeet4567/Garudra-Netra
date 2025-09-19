; Auto-generated. Do not edit!


(cl:in-package garudnetra-msg)


;//! \htmlinclude MissionSummary.msg.html

(cl:defclass <MissionSummary> (roslisp-msg-protocol:ros-message)
  ((flight_time
    :reader flight_time
    :initarg :flight_time
    :type cl:float
    :initform 0.0)
   (area_covered
    :reader area_covered
    :initarg :area_covered
    :type cl:float
    :initform 0.0)
   (detections_count
    :reader detections_count
    :initarg :detections_count
    :type cl:integer
    :initform 0)
   (errors
    :reader errors
    :initarg :errors
    :type cl:integer
    :initform 0)
   (detection_classes
    :reader detection_classes
    :initarg :detection_classes
    :type (cl:vector cl:string)
   :initform (cl:make-array 0 :element-type 'cl:string :initial-element ""))
   (summary_report_path
    :reader summary_report_path
    :initarg :summary_report_path
    :type cl:string
    :initform "")
   (generated_at
    :reader generated_at
    :initarg :generated_at
    :type cl:real
    :initform 0))
)

(cl:defclass MissionSummary (<MissionSummary>)
  ())

(cl:defmethod cl:initialize-instance :after ((m <MissionSummary>) cl:&rest args)
  (cl:declare (cl:ignorable args))
  (cl:unless (cl:typep m 'MissionSummary)
    (roslisp-msg-protocol:msg-deprecation-warning "using old message class name garudnetra-msg:<MissionSummary> is deprecated: use garudnetra-msg:MissionSummary instead.")))

(cl:ensure-generic-function 'flight_time-val :lambda-list '(m))
(cl:defmethod flight_time-val ((m <MissionSummary>))
  (roslisp-msg-protocol:msg-deprecation-warning "Using old-style slot reader garudnetra-msg:flight_time-val is deprecated.  Use garudnetra-msg:flight_time instead.")
  (flight_time m))

(cl:ensure-generic-function 'area_covered-val :lambda-list '(m))
(cl:defmethod area_covered-val ((m <MissionSummary>))
  (roslisp-msg-protocol:msg-deprecation-warning "Using old-style slot reader garudnetra-msg:area_covered-val is deprecated.  Use garudnetra-msg:area_covered instead.")
  (area_covered m))

(cl:ensure-generic-function 'detections_count-val :lambda-list '(m))
(cl:defmethod detections_count-val ((m <MissionSummary>))
  (roslisp-msg-protocol:msg-deprecation-warning "Using old-style slot reader garudnetra-msg:detections_count-val is deprecated.  Use garudnetra-msg:detections_count instead.")
  (detections_count m))

(cl:ensure-generic-function 'errors-val :lambda-list '(m))
(cl:defmethod errors-val ((m <MissionSummary>))
  (roslisp-msg-protocol:msg-deprecation-warning "Using old-style slot reader garudnetra-msg:errors-val is deprecated.  Use garudnetra-msg:errors instead.")
  (errors m))

(cl:ensure-generic-function 'detection_classes-val :lambda-list '(m))
(cl:defmethod detection_classes-val ((m <MissionSummary>))
  (roslisp-msg-protocol:msg-deprecation-warning "Using old-style slot reader garudnetra-msg:detection_classes-val is deprecated.  Use garudnetra-msg:detection_classes instead.")
  (detection_classes m))

(cl:ensure-generic-function 'summary_report_path-val :lambda-list '(m))
(cl:defmethod summary_report_path-val ((m <MissionSummary>))
  (roslisp-msg-protocol:msg-deprecation-warning "Using old-style slot reader garudnetra-msg:summary_report_path-val is deprecated.  Use garudnetra-msg:summary_report_path instead.")
  (summary_report_path m))

(cl:ensure-generic-function 'generated_at-val :lambda-list '(m))
(cl:defmethod generated_at-val ((m <MissionSummary>))
  (roslisp-msg-protocol:msg-deprecation-warning "Using old-style slot reader garudnetra-msg:generated_at-val is deprecated.  Use garudnetra-msg:generated_at instead.")
  (generated_at m))
(cl:defmethod roslisp-msg-protocol:serialize ((msg <MissionSummary>) ostream)
  "Serializes a message object of type '<MissionSummary>"
  (cl:let ((bits (roslisp-utils:encode-single-float-bits (cl:slot-value msg 'flight_time))))
    (cl:write-byte (cl:ldb (cl:byte 8 0) bits) ostream)
    (cl:write-byte (cl:ldb (cl:byte 8 8) bits) ostream)
    (cl:write-byte (cl:ldb (cl:byte 8 16) bits) ostream)
    (cl:write-byte (cl:ldb (cl:byte 8 24) bits) ostream))
  (cl:let ((bits (roslisp-utils:encode-single-float-bits (cl:slot-value msg 'area_covered))))
    (cl:write-byte (cl:ldb (cl:byte 8 0) bits) ostream)
    (cl:write-byte (cl:ldb (cl:byte 8 8) bits) ostream)
    (cl:write-byte (cl:ldb (cl:byte 8 16) bits) ostream)
    (cl:write-byte (cl:ldb (cl:byte 8 24) bits) ostream))
  (cl:let* ((signed (cl:slot-value msg 'detections_count)) (unsigned (cl:if (cl:< signed 0) (cl:+ signed 4294967296) signed)))
    (cl:write-byte (cl:ldb (cl:byte 8 0) unsigned) ostream)
    (cl:write-byte (cl:ldb (cl:byte 8 8) unsigned) ostream)
    (cl:write-byte (cl:ldb (cl:byte 8 16) unsigned) ostream)
    (cl:write-byte (cl:ldb (cl:byte 8 24) unsigned) ostream)
    )
  (cl:let* ((signed (cl:slot-value msg 'errors)) (unsigned (cl:if (cl:< signed 0) (cl:+ signed 4294967296) signed)))
    (cl:write-byte (cl:ldb (cl:byte 8 0) unsigned) ostream)
    (cl:write-byte (cl:ldb (cl:byte 8 8) unsigned) ostream)
    (cl:write-byte (cl:ldb (cl:byte 8 16) unsigned) ostream)
    (cl:write-byte (cl:ldb (cl:byte 8 24) unsigned) ostream)
    )
  (cl:let ((__ros_arr_len (cl:length (cl:slot-value msg 'detection_classes))))
    (cl:write-byte (cl:ldb (cl:byte 8 0) __ros_arr_len) ostream)
    (cl:write-byte (cl:ldb (cl:byte 8 8) __ros_arr_len) ostream)
    (cl:write-byte (cl:ldb (cl:byte 8 16) __ros_arr_len) ostream)
    (cl:write-byte (cl:ldb (cl:byte 8 24) __ros_arr_len) ostream))
  (cl:map cl:nil #'(cl:lambda (ele) (cl:let ((__ros_str_len (cl:length ele)))
    (cl:write-byte (cl:ldb (cl:byte 8 0) __ros_str_len) ostream)
    (cl:write-byte (cl:ldb (cl:byte 8 8) __ros_str_len) ostream)
    (cl:write-byte (cl:ldb (cl:byte 8 16) __ros_str_len) ostream)
    (cl:write-byte (cl:ldb (cl:byte 8 24) __ros_str_len) ostream))
  (cl:map cl:nil #'(cl:lambda (c) (cl:write-byte (cl:char-code c) ostream)) ele))
   (cl:slot-value msg 'detection_classes))
  (cl:let ((__ros_str_len (cl:length (cl:slot-value msg 'summary_report_path))))
    (cl:write-byte (cl:ldb (cl:byte 8 0) __ros_str_len) ostream)
    (cl:write-byte (cl:ldb (cl:byte 8 8) __ros_str_len) ostream)
    (cl:write-byte (cl:ldb (cl:byte 8 16) __ros_str_len) ostream)
    (cl:write-byte (cl:ldb (cl:byte 8 24) __ros_str_len) ostream))
  (cl:map cl:nil #'(cl:lambda (c) (cl:write-byte (cl:char-code c) ostream)) (cl:slot-value msg 'summary_report_path))
  (cl:let ((__sec (cl:floor (cl:slot-value msg 'generated_at)))
        (__nsec (cl:round (cl:* 1e9 (cl:- (cl:slot-value msg 'generated_at) (cl:floor (cl:slot-value msg 'generated_at)))))))
    (cl:write-byte (cl:ldb (cl:byte 8 0) __sec) ostream)
    (cl:write-byte (cl:ldb (cl:byte 8 8) __sec) ostream)
    (cl:write-byte (cl:ldb (cl:byte 8 16) __sec) ostream)
    (cl:write-byte (cl:ldb (cl:byte 8 24) __sec) ostream)
    (cl:write-byte (cl:ldb (cl:byte 8 0) __nsec) ostream)
    (cl:write-byte (cl:ldb (cl:byte 8 8) __nsec) ostream)
    (cl:write-byte (cl:ldb (cl:byte 8 16) __nsec) ostream)
    (cl:write-byte (cl:ldb (cl:byte 8 24) __nsec) ostream))
)
(cl:defmethod roslisp-msg-protocol:deserialize ((msg <MissionSummary>) istream)
  "Deserializes a message object of type '<MissionSummary>"
    (cl:let ((bits 0))
      (cl:setf (cl:ldb (cl:byte 8 0) bits) (cl:read-byte istream))
      (cl:setf (cl:ldb (cl:byte 8 8) bits) (cl:read-byte istream))
      (cl:setf (cl:ldb (cl:byte 8 16) bits) (cl:read-byte istream))
      (cl:setf (cl:ldb (cl:byte 8 24) bits) (cl:read-byte istream))
    (cl:setf (cl:slot-value msg 'flight_time) (roslisp-utils:decode-single-float-bits bits)))
    (cl:let ((bits 0))
      (cl:setf (cl:ldb (cl:byte 8 0) bits) (cl:read-byte istream))
      (cl:setf (cl:ldb (cl:byte 8 8) bits) (cl:read-byte istream))
      (cl:setf (cl:ldb (cl:byte 8 16) bits) (cl:read-byte istream))
      (cl:setf (cl:ldb (cl:byte 8 24) bits) (cl:read-byte istream))
    (cl:setf (cl:slot-value msg 'area_covered) (roslisp-utils:decode-single-float-bits bits)))
    (cl:let ((unsigned 0))
      (cl:setf (cl:ldb (cl:byte 8 0) unsigned) (cl:read-byte istream))
      (cl:setf (cl:ldb (cl:byte 8 8) unsigned) (cl:read-byte istream))
      (cl:setf (cl:ldb (cl:byte 8 16) unsigned) (cl:read-byte istream))
      (cl:setf (cl:ldb (cl:byte 8 24) unsigned) (cl:read-byte istream))
      (cl:setf (cl:slot-value msg 'detections_count) (cl:if (cl:< unsigned 2147483648) unsigned (cl:- unsigned 4294967296))))
    (cl:let ((unsigned 0))
      (cl:setf (cl:ldb (cl:byte 8 0) unsigned) (cl:read-byte istream))
      (cl:setf (cl:ldb (cl:byte 8 8) unsigned) (cl:read-byte istream))
      (cl:setf (cl:ldb (cl:byte 8 16) unsigned) (cl:read-byte istream))
      (cl:setf (cl:ldb (cl:byte 8 24) unsigned) (cl:read-byte istream))
      (cl:setf (cl:slot-value msg 'errors) (cl:if (cl:< unsigned 2147483648) unsigned (cl:- unsigned 4294967296))))
  (cl:let ((__ros_arr_len 0))
    (cl:setf (cl:ldb (cl:byte 8 0) __ros_arr_len) (cl:read-byte istream))
    (cl:setf (cl:ldb (cl:byte 8 8) __ros_arr_len) (cl:read-byte istream))
    (cl:setf (cl:ldb (cl:byte 8 16) __ros_arr_len) (cl:read-byte istream))
    (cl:setf (cl:ldb (cl:byte 8 24) __ros_arr_len) (cl:read-byte istream))
  (cl:setf (cl:slot-value msg 'detection_classes) (cl:make-array __ros_arr_len))
  (cl:let ((vals (cl:slot-value msg 'detection_classes)))
    (cl:dotimes (i __ros_arr_len)
    (cl:let ((__ros_str_len 0))
      (cl:setf (cl:ldb (cl:byte 8 0) __ros_str_len) (cl:read-byte istream))
      (cl:setf (cl:ldb (cl:byte 8 8) __ros_str_len) (cl:read-byte istream))
      (cl:setf (cl:ldb (cl:byte 8 16) __ros_str_len) (cl:read-byte istream))
      (cl:setf (cl:ldb (cl:byte 8 24) __ros_str_len) (cl:read-byte istream))
      (cl:setf (cl:aref vals i) (cl:make-string __ros_str_len))
      (cl:dotimes (__ros_str_idx __ros_str_len msg)
        (cl:setf (cl:char (cl:aref vals i) __ros_str_idx) (cl:code-char (cl:read-byte istream))))))))
    (cl:let ((__ros_str_len 0))
      (cl:setf (cl:ldb (cl:byte 8 0) __ros_str_len) (cl:read-byte istream))
      (cl:setf (cl:ldb (cl:byte 8 8) __ros_str_len) (cl:read-byte istream))
      (cl:setf (cl:ldb (cl:byte 8 16) __ros_str_len) (cl:read-byte istream))
      (cl:setf (cl:ldb (cl:byte 8 24) __ros_str_len) (cl:read-byte istream))
      (cl:setf (cl:slot-value msg 'summary_report_path) (cl:make-string __ros_str_len))
      (cl:dotimes (__ros_str_idx __ros_str_len msg)
        (cl:setf (cl:char (cl:slot-value msg 'summary_report_path) __ros_str_idx) (cl:code-char (cl:read-byte istream)))))
    (cl:let ((__sec 0) (__nsec 0))
      (cl:setf (cl:ldb (cl:byte 8 0) __sec) (cl:read-byte istream))
      (cl:setf (cl:ldb (cl:byte 8 8) __sec) (cl:read-byte istream))
      (cl:setf (cl:ldb (cl:byte 8 16) __sec) (cl:read-byte istream))
      (cl:setf (cl:ldb (cl:byte 8 24) __sec) (cl:read-byte istream))
      (cl:setf (cl:ldb (cl:byte 8 0) __nsec) (cl:read-byte istream))
      (cl:setf (cl:ldb (cl:byte 8 8) __nsec) (cl:read-byte istream))
      (cl:setf (cl:ldb (cl:byte 8 16) __nsec) (cl:read-byte istream))
      (cl:setf (cl:ldb (cl:byte 8 24) __nsec) (cl:read-byte istream))
      (cl:setf (cl:slot-value msg 'generated_at) (cl:+ (cl:coerce __sec 'cl:double-float) (cl:/ __nsec 1e9))))
  msg
)
(cl:defmethod roslisp-msg-protocol:ros-datatype ((msg (cl:eql '<MissionSummary>)))
  "Returns string type for a message object of type '<MissionSummary>"
  "garudnetra/MissionSummary")
(cl:defmethod roslisp-msg-protocol:ros-datatype ((msg (cl:eql 'MissionSummary)))
  "Returns string type for a message object of type 'MissionSummary"
  "garudnetra/MissionSummary")
(cl:defmethod roslisp-msg-protocol:md5sum ((type (cl:eql '<MissionSummary>)))
  "Returns md5sum for a message object of type '<MissionSummary>"
  "0ae077c7248f1c3fc270daee19f56d77")
(cl:defmethod roslisp-msg-protocol:md5sum ((type (cl:eql 'MissionSummary)))
  "Returns md5sum for a message object of type 'MissionSummary"
  "0ae077c7248f1c3fc270daee19f56d77")
(cl:defmethod roslisp-msg-protocol:message-definition ((type (cl:eql '<MissionSummary>)))
  "Returns full string definition for message of type '<MissionSummary>"
  (cl:format cl:nil "float32 flight_time~%float32 area_covered~%int32 detections_count~%int32 errors~%string[] detection_classes~%string summary_report_path~%time generated_at~%~%~%~%"))
(cl:defmethod roslisp-msg-protocol:message-definition ((type (cl:eql 'MissionSummary)))
  "Returns full string definition for message of type 'MissionSummary"
  (cl:format cl:nil "float32 flight_time~%float32 area_covered~%int32 detections_count~%int32 errors~%string[] detection_classes~%string summary_report_path~%time generated_at~%~%~%~%"))
(cl:defmethod roslisp-msg-protocol:serialization-length ((msg <MissionSummary>))
  (cl:+ 0
     4
     4
     4
     4
     4 (cl:reduce #'cl:+ (cl:slot-value msg 'detection_classes) :key #'(cl:lambda (ele) (cl:declare (cl:ignorable ele)) (cl:+ 4 (cl:length ele))))
     4 (cl:length (cl:slot-value msg 'summary_report_path))
     8
))
(cl:defmethod roslisp-msg-protocol:ros-message-to-list ((msg <MissionSummary>))
  "Converts a ROS message object to a list"
  (cl:list 'MissionSummary
    (cl:cons ':flight_time (flight_time msg))
    (cl:cons ':area_covered (area_covered msg))
    (cl:cons ':detections_count (detections_count msg))
    (cl:cons ':errors (errors msg))
    (cl:cons ':detection_classes (detection_classes msg))
    (cl:cons ':summary_report_path (summary_report_path msg))
    (cl:cons ':generated_at (generated_at msg))
))

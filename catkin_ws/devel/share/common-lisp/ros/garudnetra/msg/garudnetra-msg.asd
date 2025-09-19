
(cl:in-package :asdf)

(defsystem "garudnetra-msg"
  :depends-on (:roslisp-msg-protocol :roslisp-utils )
  :components ((:file "_package")
    (:file "Detection" :depends-on ("_package_Detection"))
    (:file "_package_Detection" :depends-on ("_package"))
    (:file "MissionSummary" :depends-on ("_package_MissionSummary"))
    (:file "_package_MissionSummary" :depends-on ("_package"))
    (:file "Telemetry" :depends-on ("_package_Telemetry"))
    (:file "_package_Telemetry" :depends-on ("_package"))
  ))
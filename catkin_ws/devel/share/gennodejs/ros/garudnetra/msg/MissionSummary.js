// Auto-generated. Do not edit!

// (in-package garudnetra.msg)


"use strict";

const _serializer = _ros_msg_utils.Serialize;
const _arraySerializer = _serializer.Array;
const _deserializer = _ros_msg_utils.Deserialize;
const _arrayDeserializer = _deserializer.Array;
const _finder = _ros_msg_utils.Find;
const _getByteLength = _ros_msg_utils.getByteLength;

//-----------------------------------------------------------

class MissionSummary {
  constructor(initObj={}) {
    if (initObj === null) {
      // initObj === null is a special case for deserialization where we don't initialize fields
      this.flight_time = null;
      this.area_covered = null;
      this.detections_count = null;
      this.errors = null;
      this.detection_classes = null;
      this.summary_report_path = null;
      this.generated_at = null;
    }
    else {
      if (initObj.hasOwnProperty('flight_time')) {
        this.flight_time = initObj.flight_time
      }
      else {
        this.flight_time = 0.0;
      }
      if (initObj.hasOwnProperty('area_covered')) {
        this.area_covered = initObj.area_covered
      }
      else {
        this.area_covered = 0.0;
      }
      if (initObj.hasOwnProperty('detections_count')) {
        this.detections_count = initObj.detections_count
      }
      else {
        this.detections_count = 0;
      }
      if (initObj.hasOwnProperty('errors')) {
        this.errors = initObj.errors
      }
      else {
        this.errors = 0;
      }
      if (initObj.hasOwnProperty('detection_classes')) {
        this.detection_classes = initObj.detection_classes
      }
      else {
        this.detection_classes = [];
      }
      if (initObj.hasOwnProperty('summary_report_path')) {
        this.summary_report_path = initObj.summary_report_path
      }
      else {
        this.summary_report_path = '';
      }
      if (initObj.hasOwnProperty('generated_at')) {
        this.generated_at = initObj.generated_at
      }
      else {
        this.generated_at = {secs: 0, nsecs: 0};
      }
    }
  }

  static serialize(obj, buffer, bufferOffset) {
    // Serializes a message object of type MissionSummary
    // Serialize message field [flight_time]
    bufferOffset = _serializer.float32(obj.flight_time, buffer, bufferOffset);
    // Serialize message field [area_covered]
    bufferOffset = _serializer.float32(obj.area_covered, buffer, bufferOffset);
    // Serialize message field [detections_count]
    bufferOffset = _serializer.int32(obj.detections_count, buffer, bufferOffset);
    // Serialize message field [errors]
    bufferOffset = _serializer.int32(obj.errors, buffer, bufferOffset);
    // Serialize message field [detection_classes]
    bufferOffset = _arraySerializer.string(obj.detection_classes, buffer, bufferOffset, null);
    // Serialize message field [summary_report_path]
    bufferOffset = _serializer.string(obj.summary_report_path, buffer, bufferOffset);
    // Serialize message field [generated_at]
    bufferOffset = _serializer.time(obj.generated_at, buffer, bufferOffset);
    return bufferOffset;
  }

  static deserialize(buffer, bufferOffset=[0]) {
    //deserializes a message object of type MissionSummary
    let len;
    let data = new MissionSummary(null);
    // Deserialize message field [flight_time]
    data.flight_time = _deserializer.float32(buffer, bufferOffset);
    // Deserialize message field [area_covered]
    data.area_covered = _deserializer.float32(buffer, bufferOffset);
    // Deserialize message field [detections_count]
    data.detections_count = _deserializer.int32(buffer, bufferOffset);
    // Deserialize message field [errors]
    data.errors = _deserializer.int32(buffer, bufferOffset);
    // Deserialize message field [detection_classes]
    data.detection_classes = _arrayDeserializer.string(buffer, bufferOffset, null)
    // Deserialize message field [summary_report_path]
    data.summary_report_path = _deserializer.string(buffer, bufferOffset);
    // Deserialize message field [generated_at]
    data.generated_at = _deserializer.time(buffer, bufferOffset);
    return data;
  }

  static getMessageSize(object) {
    let length = 0;
    object.detection_classes.forEach((val) => {
      length += 4 + val.length;
    });
    length += object.summary_report_path.length;
    return length + 32;
  }

  static datatype() {
    // Returns string type for a message object
    return 'garudnetra/MissionSummary';
  }

  static md5sum() {
    //Returns md5sum for a message object
    return '0ae077c7248f1c3fc270daee19f56d77';
  }

  static messageDefinition() {
    // Returns full string definition for message
    return `
    float32 flight_time
    float32 area_covered
    int32 detections_count
    int32 errors
    string[] detection_classes
    string summary_report_path
    time generated_at
    
    
    `;
  }

  static Resolve(msg) {
    // deep-construct a valid message object instance of whatever was passed in
    if (typeof msg !== 'object' || msg === null) {
      msg = {};
    }
    const resolved = new MissionSummary(null);
    if (msg.flight_time !== undefined) {
      resolved.flight_time = msg.flight_time;
    }
    else {
      resolved.flight_time = 0.0
    }

    if (msg.area_covered !== undefined) {
      resolved.area_covered = msg.area_covered;
    }
    else {
      resolved.area_covered = 0.0
    }

    if (msg.detections_count !== undefined) {
      resolved.detections_count = msg.detections_count;
    }
    else {
      resolved.detections_count = 0
    }

    if (msg.errors !== undefined) {
      resolved.errors = msg.errors;
    }
    else {
      resolved.errors = 0
    }

    if (msg.detection_classes !== undefined) {
      resolved.detection_classes = msg.detection_classes;
    }
    else {
      resolved.detection_classes = []
    }

    if (msg.summary_report_path !== undefined) {
      resolved.summary_report_path = msg.summary_report_path;
    }
    else {
      resolved.summary_report_path = ''
    }

    if (msg.generated_at !== undefined) {
      resolved.generated_at = msg.generated_at;
    }
    else {
      resolved.generated_at = {secs: 0, nsecs: 0}
    }

    return resolved;
    }
};

module.exports = MissionSummary;

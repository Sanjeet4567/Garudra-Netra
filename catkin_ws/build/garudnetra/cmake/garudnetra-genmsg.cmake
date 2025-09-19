# generated from genmsg/cmake/pkg-genmsg.cmake.em

message(STATUS "garudnetra: 3 messages, 0 services")

set(MSG_I_FLAGS "-Igarudnetra:/home/ankitjetson/catkin_ws/src/garudnetra/msg;-Idarknet_ros_msgs:/home/ankitjetson/catkin_ws/src/darknet_ros/darknet_ros_msgs/msg;-Idarknet_ros_msgs:/home/ankitjetson/catkin_ws/devel/share/darknet_ros_msgs/msg;-Igeometry_msgs:/opt/ros/melodic/share/geometry_msgs/cmake/../msg;-Isensor_msgs:/opt/ros/melodic/share/sensor_msgs/cmake/../msg;-Istd_msgs:/opt/ros/melodic/share/std_msgs/cmake/../msg;-Iactionlib_msgs:/opt/ros/melodic/share/actionlib_msgs/cmake/../msg")

# Find all generators
find_package(gencpp REQUIRED)
find_package(geneus REQUIRED)
find_package(genlisp REQUIRED)
find_package(gennodejs REQUIRED)
find_package(genpy REQUIRED)

add_custom_target(garudnetra_generate_messages ALL)

# verify that message/service dependencies have not changed since configure



get_filename_component(_filename "/home/ankitjetson/catkin_ws/src/garudnetra/msg/MissionSummary.msg" NAME_WE)
add_custom_target(_garudnetra_generate_messages_check_deps_${_filename}
  COMMAND ${CATKIN_ENV} ${PYTHON_EXECUTABLE} ${GENMSG_CHECK_DEPS_SCRIPT} "garudnetra" "/home/ankitjetson/catkin_ws/src/garudnetra/msg/MissionSummary.msg" ""
)

get_filename_component(_filename "/home/ankitjetson/catkin_ws/src/garudnetra/msg/Detection.msg" NAME_WE)
add_custom_target(_garudnetra_generate_messages_check_deps_${_filename}
  COMMAND ${CATKIN_ENV} ${PYTHON_EXECUTABLE} ${GENMSG_CHECK_DEPS_SCRIPT} "garudnetra" "/home/ankitjetson/catkin_ws/src/garudnetra/msg/Detection.msg" ""
)

get_filename_component(_filename "/home/ankitjetson/catkin_ws/src/garudnetra/msg/Telemetry.msg" NAME_WE)
add_custom_target(_garudnetra_generate_messages_check_deps_${_filename}
  COMMAND ${CATKIN_ENV} ${PYTHON_EXECUTABLE} ${GENMSG_CHECK_DEPS_SCRIPT} "garudnetra" "/home/ankitjetson/catkin_ws/src/garudnetra/msg/Telemetry.msg" ""
)

#
#  langs = gencpp;geneus;genlisp;gennodejs;genpy
#

### Section generating for lang: gencpp
### Generating Messages
_generate_msg_cpp(garudnetra
  "/home/ankitjetson/catkin_ws/src/garudnetra/msg/MissionSummary.msg"
  "${MSG_I_FLAGS}"
  ""
  ${CATKIN_DEVEL_PREFIX}/${gencpp_INSTALL_DIR}/garudnetra
)
_generate_msg_cpp(garudnetra
  "/home/ankitjetson/catkin_ws/src/garudnetra/msg/Detection.msg"
  "${MSG_I_FLAGS}"
  ""
  ${CATKIN_DEVEL_PREFIX}/${gencpp_INSTALL_DIR}/garudnetra
)
_generate_msg_cpp(garudnetra
  "/home/ankitjetson/catkin_ws/src/garudnetra/msg/Telemetry.msg"
  "${MSG_I_FLAGS}"
  ""
  ${CATKIN_DEVEL_PREFIX}/${gencpp_INSTALL_DIR}/garudnetra
)

### Generating Services

### Generating Module File
_generate_module_cpp(garudnetra
  ${CATKIN_DEVEL_PREFIX}/${gencpp_INSTALL_DIR}/garudnetra
  "${ALL_GEN_OUTPUT_FILES_cpp}"
)

add_custom_target(garudnetra_generate_messages_cpp
  DEPENDS ${ALL_GEN_OUTPUT_FILES_cpp}
)
add_dependencies(garudnetra_generate_messages garudnetra_generate_messages_cpp)

# add dependencies to all check dependencies targets
get_filename_component(_filename "/home/ankitjetson/catkin_ws/src/garudnetra/msg/MissionSummary.msg" NAME_WE)
add_dependencies(garudnetra_generate_messages_cpp _garudnetra_generate_messages_check_deps_${_filename})
get_filename_component(_filename "/home/ankitjetson/catkin_ws/src/garudnetra/msg/Detection.msg" NAME_WE)
add_dependencies(garudnetra_generate_messages_cpp _garudnetra_generate_messages_check_deps_${_filename})
get_filename_component(_filename "/home/ankitjetson/catkin_ws/src/garudnetra/msg/Telemetry.msg" NAME_WE)
add_dependencies(garudnetra_generate_messages_cpp _garudnetra_generate_messages_check_deps_${_filename})

# target for backward compatibility
add_custom_target(garudnetra_gencpp)
add_dependencies(garudnetra_gencpp garudnetra_generate_messages_cpp)

# register target for catkin_package(EXPORTED_TARGETS)
list(APPEND ${PROJECT_NAME}_EXPORTED_TARGETS garudnetra_generate_messages_cpp)

### Section generating for lang: geneus
### Generating Messages
_generate_msg_eus(garudnetra
  "/home/ankitjetson/catkin_ws/src/garudnetra/msg/MissionSummary.msg"
  "${MSG_I_FLAGS}"
  ""
  ${CATKIN_DEVEL_PREFIX}/${geneus_INSTALL_DIR}/garudnetra
)
_generate_msg_eus(garudnetra
  "/home/ankitjetson/catkin_ws/src/garudnetra/msg/Detection.msg"
  "${MSG_I_FLAGS}"
  ""
  ${CATKIN_DEVEL_PREFIX}/${geneus_INSTALL_DIR}/garudnetra
)
_generate_msg_eus(garudnetra
  "/home/ankitjetson/catkin_ws/src/garudnetra/msg/Telemetry.msg"
  "${MSG_I_FLAGS}"
  ""
  ${CATKIN_DEVEL_PREFIX}/${geneus_INSTALL_DIR}/garudnetra
)

### Generating Services

### Generating Module File
_generate_module_eus(garudnetra
  ${CATKIN_DEVEL_PREFIX}/${geneus_INSTALL_DIR}/garudnetra
  "${ALL_GEN_OUTPUT_FILES_eus}"
)

add_custom_target(garudnetra_generate_messages_eus
  DEPENDS ${ALL_GEN_OUTPUT_FILES_eus}
)
add_dependencies(garudnetra_generate_messages garudnetra_generate_messages_eus)

# add dependencies to all check dependencies targets
get_filename_component(_filename "/home/ankitjetson/catkin_ws/src/garudnetra/msg/MissionSummary.msg" NAME_WE)
add_dependencies(garudnetra_generate_messages_eus _garudnetra_generate_messages_check_deps_${_filename})
get_filename_component(_filename "/home/ankitjetson/catkin_ws/src/garudnetra/msg/Detection.msg" NAME_WE)
add_dependencies(garudnetra_generate_messages_eus _garudnetra_generate_messages_check_deps_${_filename})
get_filename_component(_filename "/home/ankitjetson/catkin_ws/src/garudnetra/msg/Telemetry.msg" NAME_WE)
add_dependencies(garudnetra_generate_messages_eus _garudnetra_generate_messages_check_deps_${_filename})

# target for backward compatibility
add_custom_target(garudnetra_geneus)
add_dependencies(garudnetra_geneus garudnetra_generate_messages_eus)

# register target for catkin_package(EXPORTED_TARGETS)
list(APPEND ${PROJECT_NAME}_EXPORTED_TARGETS garudnetra_generate_messages_eus)

### Section generating for lang: genlisp
### Generating Messages
_generate_msg_lisp(garudnetra
  "/home/ankitjetson/catkin_ws/src/garudnetra/msg/MissionSummary.msg"
  "${MSG_I_FLAGS}"
  ""
  ${CATKIN_DEVEL_PREFIX}/${genlisp_INSTALL_DIR}/garudnetra
)
_generate_msg_lisp(garudnetra
  "/home/ankitjetson/catkin_ws/src/garudnetra/msg/Detection.msg"
  "${MSG_I_FLAGS}"
  ""
  ${CATKIN_DEVEL_PREFIX}/${genlisp_INSTALL_DIR}/garudnetra
)
_generate_msg_lisp(garudnetra
  "/home/ankitjetson/catkin_ws/src/garudnetra/msg/Telemetry.msg"
  "${MSG_I_FLAGS}"
  ""
  ${CATKIN_DEVEL_PREFIX}/${genlisp_INSTALL_DIR}/garudnetra
)

### Generating Services

### Generating Module File
_generate_module_lisp(garudnetra
  ${CATKIN_DEVEL_PREFIX}/${genlisp_INSTALL_DIR}/garudnetra
  "${ALL_GEN_OUTPUT_FILES_lisp}"
)

add_custom_target(garudnetra_generate_messages_lisp
  DEPENDS ${ALL_GEN_OUTPUT_FILES_lisp}
)
add_dependencies(garudnetra_generate_messages garudnetra_generate_messages_lisp)

# add dependencies to all check dependencies targets
get_filename_component(_filename "/home/ankitjetson/catkin_ws/src/garudnetra/msg/MissionSummary.msg" NAME_WE)
add_dependencies(garudnetra_generate_messages_lisp _garudnetra_generate_messages_check_deps_${_filename})
get_filename_component(_filename "/home/ankitjetson/catkin_ws/src/garudnetra/msg/Detection.msg" NAME_WE)
add_dependencies(garudnetra_generate_messages_lisp _garudnetra_generate_messages_check_deps_${_filename})
get_filename_component(_filename "/home/ankitjetson/catkin_ws/src/garudnetra/msg/Telemetry.msg" NAME_WE)
add_dependencies(garudnetra_generate_messages_lisp _garudnetra_generate_messages_check_deps_${_filename})

# target for backward compatibility
add_custom_target(garudnetra_genlisp)
add_dependencies(garudnetra_genlisp garudnetra_generate_messages_lisp)

# register target for catkin_package(EXPORTED_TARGETS)
list(APPEND ${PROJECT_NAME}_EXPORTED_TARGETS garudnetra_generate_messages_lisp)

### Section generating for lang: gennodejs
### Generating Messages
_generate_msg_nodejs(garudnetra
  "/home/ankitjetson/catkin_ws/src/garudnetra/msg/MissionSummary.msg"
  "${MSG_I_FLAGS}"
  ""
  ${CATKIN_DEVEL_PREFIX}/${gennodejs_INSTALL_DIR}/garudnetra
)
_generate_msg_nodejs(garudnetra
  "/home/ankitjetson/catkin_ws/src/garudnetra/msg/Detection.msg"
  "${MSG_I_FLAGS}"
  ""
  ${CATKIN_DEVEL_PREFIX}/${gennodejs_INSTALL_DIR}/garudnetra
)
_generate_msg_nodejs(garudnetra
  "/home/ankitjetson/catkin_ws/src/garudnetra/msg/Telemetry.msg"
  "${MSG_I_FLAGS}"
  ""
  ${CATKIN_DEVEL_PREFIX}/${gennodejs_INSTALL_DIR}/garudnetra
)

### Generating Services

### Generating Module File
_generate_module_nodejs(garudnetra
  ${CATKIN_DEVEL_PREFIX}/${gennodejs_INSTALL_DIR}/garudnetra
  "${ALL_GEN_OUTPUT_FILES_nodejs}"
)

add_custom_target(garudnetra_generate_messages_nodejs
  DEPENDS ${ALL_GEN_OUTPUT_FILES_nodejs}
)
add_dependencies(garudnetra_generate_messages garudnetra_generate_messages_nodejs)

# add dependencies to all check dependencies targets
get_filename_component(_filename "/home/ankitjetson/catkin_ws/src/garudnetra/msg/MissionSummary.msg" NAME_WE)
add_dependencies(garudnetra_generate_messages_nodejs _garudnetra_generate_messages_check_deps_${_filename})
get_filename_component(_filename "/home/ankitjetson/catkin_ws/src/garudnetra/msg/Detection.msg" NAME_WE)
add_dependencies(garudnetra_generate_messages_nodejs _garudnetra_generate_messages_check_deps_${_filename})
get_filename_component(_filename "/home/ankitjetson/catkin_ws/src/garudnetra/msg/Telemetry.msg" NAME_WE)
add_dependencies(garudnetra_generate_messages_nodejs _garudnetra_generate_messages_check_deps_${_filename})

# target for backward compatibility
add_custom_target(garudnetra_gennodejs)
add_dependencies(garudnetra_gennodejs garudnetra_generate_messages_nodejs)

# register target for catkin_package(EXPORTED_TARGETS)
list(APPEND ${PROJECT_NAME}_EXPORTED_TARGETS garudnetra_generate_messages_nodejs)

### Section generating for lang: genpy
### Generating Messages
_generate_msg_py(garudnetra
  "/home/ankitjetson/catkin_ws/src/garudnetra/msg/MissionSummary.msg"
  "${MSG_I_FLAGS}"
  ""
  ${CATKIN_DEVEL_PREFIX}/${genpy_INSTALL_DIR}/garudnetra
)
_generate_msg_py(garudnetra
  "/home/ankitjetson/catkin_ws/src/garudnetra/msg/Detection.msg"
  "${MSG_I_FLAGS}"
  ""
  ${CATKIN_DEVEL_PREFIX}/${genpy_INSTALL_DIR}/garudnetra
)
_generate_msg_py(garudnetra
  "/home/ankitjetson/catkin_ws/src/garudnetra/msg/Telemetry.msg"
  "${MSG_I_FLAGS}"
  ""
  ${CATKIN_DEVEL_PREFIX}/${genpy_INSTALL_DIR}/garudnetra
)

### Generating Services

### Generating Module File
_generate_module_py(garudnetra
  ${CATKIN_DEVEL_PREFIX}/${genpy_INSTALL_DIR}/garudnetra
  "${ALL_GEN_OUTPUT_FILES_py}"
)

add_custom_target(garudnetra_generate_messages_py
  DEPENDS ${ALL_GEN_OUTPUT_FILES_py}
)
add_dependencies(garudnetra_generate_messages garudnetra_generate_messages_py)

# add dependencies to all check dependencies targets
get_filename_component(_filename "/home/ankitjetson/catkin_ws/src/garudnetra/msg/MissionSummary.msg" NAME_WE)
add_dependencies(garudnetra_generate_messages_py _garudnetra_generate_messages_check_deps_${_filename})
get_filename_component(_filename "/home/ankitjetson/catkin_ws/src/garudnetra/msg/Detection.msg" NAME_WE)
add_dependencies(garudnetra_generate_messages_py _garudnetra_generate_messages_check_deps_${_filename})
get_filename_component(_filename "/home/ankitjetson/catkin_ws/src/garudnetra/msg/Telemetry.msg" NAME_WE)
add_dependencies(garudnetra_generate_messages_py _garudnetra_generate_messages_check_deps_${_filename})

# target for backward compatibility
add_custom_target(garudnetra_genpy)
add_dependencies(garudnetra_genpy garudnetra_generate_messages_py)

# register target for catkin_package(EXPORTED_TARGETS)
list(APPEND ${PROJECT_NAME}_EXPORTED_TARGETS garudnetra_generate_messages_py)



if(gencpp_INSTALL_DIR AND EXISTS ${CATKIN_DEVEL_PREFIX}/${gencpp_INSTALL_DIR}/garudnetra)
  # install generated code
  install(
    DIRECTORY ${CATKIN_DEVEL_PREFIX}/${gencpp_INSTALL_DIR}/garudnetra
    DESTINATION ${gencpp_INSTALL_DIR}
  )
endif()
if(TARGET darknet_ros_msgs_generate_messages_cpp)
  add_dependencies(garudnetra_generate_messages_cpp darknet_ros_msgs_generate_messages_cpp)
endif()
if(TARGET geometry_msgs_generate_messages_cpp)
  add_dependencies(garudnetra_generate_messages_cpp geometry_msgs_generate_messages_cpp)
endif()
if(TARGET sensor_msgs_generate_messages_cpp)
  add_dependencies(garudnetra_generate_messages_cpp sensor_msgs_generate_messages_cpp)
endif()
if(TARGET std_msgs_generate_messages_cpp)
  add_dependencies(garudnetra_generate_messages_cpp std_msgs_generate_messages_cpp)
endif()

if(geneus_INSTALL_DIR AND EXISTS ${CATKIN_DEVEL_PREFIX}/${geneus_INSTALL_DIR}/garudnetra)
  # install generated code
  install(
    DIRECTORY ${CATKIN_DEVEL_PREFIX}/${geneus_INSTALL_DIR}/garudnetra
    DESTINATION ${geneus_INSTALL_DIR}
  )
endif()
if(TARGET darknet_ros_msgs_generate_messages_eus)
  add_dependencies(garudnetra_generate_messages_eus darknet_ros_msgs_generate_messages_eus)
endif()
if(TARGET geometry_msgs_generate_messages_eus)
  add_dependencies(garudnetra_generate_messages_eus geometry_msgs_generate_messages_eus)
endif()
if(TARGET sensor_msgs_generate_messages_eus)
  add_dependencies(garudnetra_generate_messages_eus sensor_msgs_generate_messages_eus)
endif()
if(TARGET std_msgs_generate_messages_eus)
  add_dependencies(garudnetra_generate_messages_eus std_msgs_generate_messages_eus)
endif()

if(genlisp_INSTALL_DIR AND EXISTS ${CATKIN_DEVEL_PREFIX}/${genlisp_INSTALL_DIR}/garudnetra)
  # install generated code
  install(
    DIRECTORY ${CATKIN_DEVEL_PREFIX}/${genlisp_INSTALL_DIR}/garudnetra
    DESTINATION ${genlisp_INSTALL_DIR}
  )
endif()
if(TARGET darknet_ros_msgs_generate_messages_lisp)
  add_dependencies(garudnetra_generate_messages_lisp darknet_ros_msgs_generate_messages_lisp)
endif()
if(TARGET geometry_msgs_generate_messages_lisp)
  add_dependencies(garudnetra_generate_messages_lisp geometry_msgs_generate_messages_lisp)
endif()
if(TARGET sensor_msgs_generate_messages_lisp)
  add_dependencies(garudnetra_generate_messages_lisp sensor_msgs_generate_messages_lisp)
endif()
if(TARGET std_msgs_generate_messages_lisp)
  add_dependencies(garudnetra_generate_messages_lisp std_msgs_generate_messages_lisp)
endif()

if(gennodejs_INSTALL_DIR AND EXISTS ${CATKIN_DEVEL_PREFIX}/${gennodejs_INSTALL_DIR}/garudnetra)
  # install generated code
  install(
    DIRECTORY ${CATKIN_DEVEL_PREFIX}/${gennodejs_INSTALL_DIR}/garudnetra
    DESTINATION ${gennodejs_INSTALL_DIR}
  )
endif()
if(TARGET darknet_ros_msgs_generate_messages_nodejs)
  add_dependencies(garudnetra_generate_messages_nodejs darknet_ros_msgs_generate_messages_nodejs)
endif()
if(TARGET geometry_msgs_generate_messages_nodejs)
  add_dependencies(garudnetra_generate_messages_nodejs geometry_msgs_generate_messages_nodejs)
endif()
if(TARGET sensor_msgs_generate_messages_nodejs)
  add_dependencies(garudnetra_generate_messages_nodejs sensor_msgs_generate_messages_nodejs)
endif()
if(TARGET std_msgs_generate_messages_nodejs)
  add_dependencies(garudnetra_generate_messages_nodejs std_msgs_generate_messages_nodejs)
endif()

if(genpy_INSTALL_DIR AND EXISTS ${CATKIN_DEVEL_PREFIX}/${genpy_INSTALL_DIR}/garudnetra)
  install(CODE "execute_process(COMMAND \"/usr/bin/python2\" -m compileall \"${CATKIN_DEVEL_PREFIX}/${genpy_INSTALL_DIR}/garudnetra\")")
  # install generated code
  install(
    DIRECTORY ${CATKIN_DEVEL_PREFIX}/${genpy_INSTALL_DIR}/garudnetra
    DESTINATION ${genpy_INSTALL_DIR}
  )
endif()
if(TARGET darknet_ros_msgs_generate_messages_py)
  add_dependencies(garudnetra_generate_messages_py darknet_ros_msgs_generate_messages_py)
endif()
if(TARGET geometry_msgs_generate_messages_py)
  add_dependencies(garudnetra_generate_messages_py geometry_msgs_generate_messages_py)
endif()
if(TARGET sensor_msgs_generate_messages_py)
  add_dependencies(garudnetra_generate_messages_py sensor_msgs_generate_messages_py)
endif()
if(TARGET std_msgs_generate_messages_py)
  add_dependencies(garudnetra_generate_messages_py std_msgs_generate_messages_py)
endif()

cmake_minimum_required(VERSION 3.8)
project(test01_msgs)

if(CMAKE_COMPILER_IS_GNUCXX OR CMAKE_CXX_COMPILER_ID MATCHES "Clang")
  add_compile_options(-Wall -Wextra -Wpedantic)
endif()

# 寻找必需的依赖包
find_package(ament_cmake REQUIRED)
find_package(rosidl_default_generators REQUIRED)

# 声明自定义接口文件（msg 和 action）
rosidl_generate_interfaces(${PROJECT_NAME}
  "msg/TwoInts.msg"
  "action/CountUp.action"
)

ament_package()

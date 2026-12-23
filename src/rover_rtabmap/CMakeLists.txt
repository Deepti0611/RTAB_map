cmake_minimum_required(VERSION 3.8)

project(rover_rtabmap)

find_package(ament_cmake REQUIRED)

install(
  DIRECTORY launch config rviz docs
  DESTINATION share/${PROJECT_NAME}
)

ament_package()

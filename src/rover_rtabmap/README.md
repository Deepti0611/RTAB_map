# Rover RTAB-Map

## Purpose

This package contains the rover-specific ROS 2 integration for RTAB-Map
RGB-D mapping using the Intel RealSense D435i.

The package does **not** contain the RTAB-Map core or the RTAB-Map ROS
wrapper source. Those are maintained separately and are built/installed
on the target rover computer.

## Hardware

Primary sensor:

- Intel RealSense D435i

The rover's existing RealSense ROS driver owns the camera.

This package consumes the camera topics produced by that existing driver.

## Current mapping pipeline

```text
Intel RealSense D435i
        |
        | existing realsense2_camera node
        |
        +------------------------------+
        |                              |
        v                              v
RGB image                       Aligned depth
/camera/camera/                 /camera/camera/
color/image_raw                 aligned_depth_to_color/
                                image_raw
        |                              |
        +---------------+--------------+
                        |
                        v
                 RTAB-Map RGB-D
                        |
                        +------------------+
                        |                  |
                        v                  v
                Visual Odometry          Mapping
                        |                  |
                        v                  v
                       odom                map

Current RTAB-
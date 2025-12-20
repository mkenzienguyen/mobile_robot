# Blind Assistance Robot with A* Path Planning

## 🎯 Project Overview
**BlindNav** is an autonomous mobile robot designed to assist visually impaired individuals through intelligent navigation and robotic guidance.

The system implements the **A\*** (A-Star) search algorithm for optimal path planning in known or semi-dynamic environments and is integrated with **ROS (Robot Operating System)** for reliable control, localization, and sensor fusion.

---

## 🚀 Core Features
- **A\* Path Planning Algorithm**: Custom implementation for efficient and optimal pathfinding with obstacle avoidance
- **ROS Navigation Stack Integration**: Seamless integration with `move_base`, `AMCL`, and costmaps
- **Hector SLAM**: Real-time mapping and localization using LiDAR/IMU data
- **Serial Communication**: PySerial-based interface with STM32 motor controllers and sensors

---

## 🔧 Technical Stack
- **Robotics Framework**: ROS Noetic 
- **Mapping & Localization**: Hector SLAM, GMapping
- **Path Planning**: Custom A\* implementation (Python)
- **Communication**: PySerial, ROS topics & services
- **Simulation**: Gazebo, RViz
- **Hardware**: STM32-based mobile robot platform

---

## 🎥 Demo

### Hector SLAM – Mapping
Real-time environment mapping using 2D LiDAR and Hector SLAM, visualized in RViz.  
▶️ [Watch Hector SLAM demo (Google Drive)](https://drive.google.com/file/d/1YDgP4wP1srmkE8WTglmckjsFbUxGAueG/view?usp=drive_link)

### Dynamic Obstacle Avoidance
Autonomous navigation with ROS Navigation Stack and A* path planning to avoid moving obstacles.  
▶️ [Watch navigation demo (Google Drive)](https://drive.google.com/file/d/1jLP9Gn4Nwg2wjg0W36xklLFZudq1ZTcv/view)

### Latest Navigation Test – Static & Dynamic Obstacles
📹 *Comprehensive navigation evaluation*  
This video presents the **latest experimental results** of the robot navigating in environments with both **static obstacles** (walls, fixed objects) and **dynamic obstacles** (moving humans/objects).

The navigation system leverages the **ROS Navigation Stack**, including **AMCL localization**, **local/global costmaps**, and **A\*** path planning to dynamically replan paths and safely reach target goals under varying obstacle conditions.

▶️ [Watch latest navigation test (Google Drive)]([PASTE_YOUR_NEW_VIDEO_LINK_HERE](https://drive.google.com/file/d/1z34ImLULJmGYsulZVsoVsWk-a_l2lOe4/view))

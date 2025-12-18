#!/usr/bin/env python3
import rospy
from nav_msgs.msg import Odometry
from geometry_msgs.msg import Twist
import matplotlib.pyplot as plt

# Danh sách lưu dữ liệu
x_data, y_data = [], []
linear_data, angular_data = [], []

def odom_callback(msg):
    x = msg.pose.pose.position.x
    y = msg.pose.pose.position.y
    x_data.append(x)
    y_data.append(y)

def cmd_vel_callback(msg):
    linear = msg.linear.x
    angular = msg.angular.z
    linear_data.append(linear)
    angular_data.append(angular)

if __name__ == '__main__':
    rospy.init_node('data_logger')

    rospy.Subscriber("/odom", Odometry, odom_callback)
    rospy.Subscriber("/cmd_vel", Twist, cmd_vel_callback)

    rate = rospy.Rate(10)  # 10 Hz
    rospy.loginfo("Logging started... Move the robot.")
    
    try:
        while not rospy.is_shutdown():
            rate.sleep()
    except KeyboardInterrupt:
        rospy.loginfo("Shutting down and plotting data...")

    # Vẽ đồ thị sau khi shutdown
    plt.figure(figsize=(10, 6))

    # 1. Quỹ đạo di chuyển
    plt.subplot(3, 1, 1)
    plt.plot(x_data, y_data, 'b-')
    plt.title("Robot Trajectory (x vs y)")
    plt.xlabel("x (m)")
    plt.ylabel("y (m)")
    plt.grid()

    # 2. Vận tốc tuyến tính
    plt.subplot(3, 1, 2)
    plt.plot(linear_data, 'g-')
    plt.title("Linear Velocity (m/s)")
    plt.xlabel("Time step")
    plt.ylabel("Linear Vel")
    plt.grid()

    # 3. Vận tốc góc
    plt.subplot(3, 1, 3)
    plt.plot(angular_data, 'r-')
    plt.title("Angular Velocity (rad/s)")
    plt.xlabel("Time step")
    plt.ylabel("Angular Vel")
    plt.grid()

    plt.tight_layout()
    plt.show()

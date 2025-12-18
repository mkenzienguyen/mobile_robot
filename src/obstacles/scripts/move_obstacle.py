#!/usr/bin/env python
import rospy
from gazebo_msgs.msg import ModelState
import math

rospy.init_node('move_obstacle_node')
pub = rospy.Publisher('/gazebo/set_model_state', ModelState, queue_size=10)

rate = rospy.Rate(30)  # Hz
t = 0.0

while not rospy.is_shutdown():
    x = -3
    y = 2.5 + 2.5 * math.sin(t)
    z = 0

    state_msg = ModelState()
    state_msg.model_name = 'moving_box'   # tên trùng với model bạn spawn trong .world
    state_msg.pose.position.x = x
    state_msg.pose.position.y = y
    state_msg.pose.position.z = z
    state_msg.pose.orientation.w = 1.0
    state_msg.reference_frame = 'world'

    pub.publish(state_msg)

    t += 0.015
    rate.sleep()

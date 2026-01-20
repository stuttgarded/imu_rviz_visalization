from launch import LaunchDescription
from launch_ros.actions import Node
from launch.substitutions import Command, PathJoinSubstitution
from launch_ros.substitutions import FindPackageShare
import os

def generate_launch_description():
    pkg_name = 'imu_rviz_visualization'
    urdf_path = PathJoinSubstitution([
        FindPackageShare(pkg_name),
        'urdf',
        'imu_square.urdf.xacro'
    ])

    robot_description_content = Command(['xacro ', urdf_path])
    robot_description = {'robot_description': robot_description_content}

    rviz_config_path = PathJoinSubstitution([
        FindPackageShare(pkg_name),
        'rviz',
        'rviz_config.rviz'
    ])

    robot_state_publisher_node = Node(
        package='robot_state_publisher',
        executable='robot_state_publisher',
        name='robot_state_publisher',
        output='screen',
        parameters=[robot_description]
    )

    rviz_node = Node(
        package='rviz2',
        executable='rviz2',
        name='rviz2',
        output='screen',
        arguments=['-d', rviz_config_path], # Commenting out RViz config
        parameters=[robot_description]
    )

    imu_publisher_node = Node(
        package=pkg_name,
        executable='imu_publisher',
        name='imu_publisher',
        output='screen'
    )

    imu_tf_publisher_node = Node(
        package=pkg_name,
        executable='imu_tf_publisher',
        name='imu_tf_publisher',
        output='screen'
    )

    return LaunchDescription([
        rviz_node,
        imu_publisher_node,
        robot_state_publisher_node,
        imu_tf_publisher_node,
    ])
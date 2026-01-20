import os
import sys
import time
import smbus
import numpy as np
import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Imu
from geometry_msgs.msg import Quaternion
from tf_transformations import quaternion_from_euler
from imusensor.MPU9250 import MPU9250
from imusensor.filters import kalman
from ament_index_python.packages import get_package_share_directory

class IMUPublisher(Node):
    def __init__(self):
        super().__init__('imu_publisher')
        self.publisher_ = self.create_publisher(Imu, 'imu/data_raw', 10)
        self.sensorfusion = kalman.Kalman()
        self.declare_parameter('calibration_file', 'calib/calib.json')
        self.calibration_file = self.get_parameter('calibration_file').get_parameter_value().string_value

        self.address = 0x68
        try:
            self.bus = smbus.SMBus(5)
            self.imu = MPU9250.MPU9250(self.bus, self.address)
            self.imu.begin()
            dirName = os.path.dirname(__file__)
            calib_file_path = os.path.join(dirName, self.calibration_file)
            pkg_path = get_package_share_directory('imu_rviz_visualization')
            calib_file_path = os.path.join(pkg_path, self.calibration_file)  #
            print('calib_file_path: ', calib_file_path)
            if os.path.exists(calib_file_path):
                self.imu.loadCalibDataFromFile(calib_file_path)
                self.get_logger().info(f"Loaded calibration data from: {calib_file_path}")
            else:
                self.get_logger().warn(f"Calibration file not found: {calib_file_path}. Running without calibration.")

            self.imu.readSensor()
            self.imu.computeOrientation()
            self.sensorfusion.roll = self.imu.roll
            self.sensorfusion.pitch = self.imu.pitch
            self.sensorfusion.yaw = self.imu.yaw
        except Exception as e:
            self.get_logger().error(f"Error initializing IMU: {e}")
            sys.exit(1)

        self.timer = self.create_timer(0.01, self.publish_imu_data)
        self.get_logger().info('IMU publisher node started')
        self.currTime = self.get_clock().now()

    def publish_imu_data(self):
        try:
            self.imu.readSensor()
            self.imu.computeOrientation()
            newTime = self.get_clock().now()
            duration = newTime - self.currTime
            dt = duration.nanoseconds / 1e9  # Convert nanoseconds to seconds
            self.currTime = newTime

            self.sensorfusion.computeAndUpdateRollPitchYaw(
                self.imu.AccelVals[0], self.imu.AccelVals[1], self.imu.AccelVals[2],
                self.imu.GyroVals[0], self.imu.GyroVals[1], self.imu.GyroVals[2],
                self.imu.MagVals[0], self.imu.MagVals[1], self.imu.MagVals[2], dt
            )

            imu_msg = Imu()
            imu_msg.header.stamp = self.get_clock().now().to_msg()
            imu_msg.header.frame_id = 'imu_frame'  # Define a frame ID

            # Orientation as quaternion (using Kalman filter output)
            q = quaternion_from_euler(np.radians(self.sensorfusion.roll),
                                     np.radians(self.sensorfusion.pitch),
                                     np.radians(self.sensorfusion.yaw))
            imu_msg.orientation.x = q[0]
            imu_msg.orientation.y = q[1]
            imu_msg.orientation.z = q[2]
            imu_msg.orientation.w = q[3]

            # Angular velocity (from raw gyro data)
            imu_msg.angular_velocity.x = np.radians(self.imu.GyroVals[0])
            imu_msg.angular_velocity.y = np.radians(self.imu.GyroVals[1])
            imu_msg.angular_velocity.z = np.radians(self.imu.GyroVals[2])

            # Linear acceleration (from raw accelerometer data)
            imu_msg.linear_acceleration.x = self.imu.AccelVals[0]
            imu_msg.linear_acceleration.y = self.imu.AccelVals[1]
            imu_msg.linear_acceleration.z = self.imu.AccelVals[2]

            self.publisher_.publish(imu_msg)
            # self.get_logger().info('Published IMU data') # Optional: for debugging
        except Exception as e:
            self.get_logger().error(f"Error reading or publishing IMU data: {e}")

def main(args=None):
    rclpy.init(args=args)
    imu_publisher = IMUPublisher()
    rclpy.spin(imu_publisher)
    imu_publisher.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
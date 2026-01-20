import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Imu
from geometry_msgs.msg import TransformStamped
import tf2_ros
from tf_transformations import quaternion_from_euler

class IMUTransformPublisher(Node):
    def __init__(self):
        super().__init__('imu_tf_publisher')
        self.subscription = self.create_subscription(
            Imu,
            '/imu/data_raw',
            self.imu_callback,
            10)
        self.tf_broadcaster = tf2_ros.TransformBroadcaster(self)

    def imu_callback(self, msg):
        transform_stamped = TransformStamped()
        transform_stamped.header.stamp = self.get_clock().now().to_msg()
        transform_stamped.header.frame_id = 'world'  # Parent frame
        transform_stamped.child_frame_id = 'imu_link' # Child frame (for the square)

        # Use the orientation from the IMU message
        transform_stamped.transform.rotation = msg.orientation

        # The position of the square can be fixed (e.g., at the origin)
        transform_stamped.transform.translation.x = 0.0
        transform_stamped.transform.translation.y = 0.0
        transform_stamped.transform.translation.z = 0.0

        self.tf_broadcaster.sendTransform(transform_stamped)

def main(args=None):
    rclpy.init(args=args)
    imu_tf_publisher = IMUTransformPublisher()
    rclpy.spin(imu_tf_publisher)
    imu_tf_publisher.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
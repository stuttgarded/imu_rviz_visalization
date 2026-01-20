# from setuptools import find_packages, setup

# package_name = 'imu_rviz_visualization'

# setup(
#     name=package_name,
#     version='0.0.0',
#     packages=find_packages(exclude=['test']),
#     data_files=[
#         ('share/ament_index/resource_index/packages',
#             ['resource/' + package_name]),
#         ('share/' + package_name, ['package.xml']),
#     ],
#     install_requires=['setuptools'],
#     zip_safe=True,
#     maintainer='sunrise',
#     maintainer_email='sunrise@todo.todo',
#     description='TODO: Package description',
#     license='TODO: License declaration',
#     tests_require=['pytest'],
#     entry_points={
#         'console_scripts': [
#         ],
#     },
# )


from setuptools import setup
import os 
from glob import glob

package_name = 'imu_rviz_visualization'

setup(
    name=package_name,
    version='0.0.0',
    packages=[package_name,'imusensor.filters','imusensor.MPU9250'],
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        # (os.path.join('share', package_name, 'urdf'), ['urdf/imu_square.urdf.xacro']),
        (os.path.join('share', package_name, 'urdf'), glob('urdf/*')),
        (os.path.join('share', package_name, 'launch'), glob('launch/*')),
        (os.path.join('share', package_name, 'rviz'), glob('rviz/*')),
        (os.path.join('share', package_name, 'calib'), glob('calib/*')),
        ('share/' + package_name, ['package.xml']), # Include package.xml and calibration file
        # ('share/' + package_name, ['package.xml', 'imu_rviz_visualization/calib/calib.json']), # Include package.xml and calibration file

    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='Your Name',  # Replace with your name
    maintainer_email='your.email@example.com',  # Replace with your email
    description='ROS 2 package to visualize IMU data in RViz',
    license='Apache License 2.0',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'imu_publisher = imu_rviz_visualization.imu_publisher:main',
            'imu_tf_publisher = imu_rviz_visualization.imu_tf_publisher:main',
        ],
    },
)
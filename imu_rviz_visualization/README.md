# MPU9250 IMU and ROS Integration 

## Setup
The is using the MPU9250 IMU and an edge device like the Raspberry Pi or RDK x3/x5. 

## Software Configurations 
Check ROS Version: 
```bash
printenv | grep ROS_DISTRO
```

Output:
```bash
ROS_DISTRO=humble
```

Check Ubuntu Version: 
```bash
lsb_release -a
```

Output: 
```bash
No LSB modules are available.
Distributor ID: Ubuntu
Description:    Ubuntu 22.04.5 LTS
Release:        22.04
Codename:       jammy
```

## Wiring 
| **MP9250 Pin**  | **Raspberry Pi Pin**   |
|-----------------|------------------------|
| VCC             | 3.3V (Pin 1)           |
| GND             | GND (Pin 6)            |
| SCL             | I2C0_SCL (Pin 5)       |
| SDA             | I2C0_SDA (Pin 3)       |


## I2C Installations 
Install these to work with I2c on the raspberry pi in python. 
```bash
sudo apt-get install -y i2c-tools
sudo apt-get install -y python3-smbus
```

## Enable I2C 
1. Run `sudo srpi-config` > `Interface Options` > `Peripheral bus config` 
1. Set the i2c channels you want to use from `disabled` to `okay` 
1. Exit after you are done 

## Verify I2C Connection 
Run this to verify i2c device is connected properly. You can try different bus numbers if you can't find it or don't know which one. 
```bash
sudo i2cdetect -y -r 0
sudo i2cdetect -y -r 1
sudo i2cdetect -y -r 2
sudo i2cdetect -y -r 3
sudo i2cdetect -y -r 4
sudo i2cdetect -y -r 5
```

If working, it sould show this:
```bash
sunrise@ubuntu:~$ sudo i2cdetect -y -r 5
     0  1  2  3  4  5  6  7  8  9  a  b  c  d  e  f
00:                         -- -- -- -- 0c -- -- -- 
10: -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- 
20: -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- 
30: -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- 
40: -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- 
50: -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- -- 
60: -- -- -- -- -- -- -- -- 68 -- -- -- -- -- -- -- 
70: -- -- -- -- -- -- -- --  
```

Note for some reason, sometimes the `0c` doesn't show for me and only see the `68`, but still works in ROS. So it might still be ok if only `68` shows. 

## Calibration 
In the `calibration.py` script, there is a calibration function and a bus_id function. If the previous method fails to find the bus id, use the function in there. Otherwise, proceed to running the calibration. 

## ROS Installations 
Depending on what you have installed already, you may or may not need to run all of these install steps: 

```bash
sudo apt update
sudo apt install rviz-default-plugins
sudo apt install ros-$ROSDISTRO-rviz-default-plugins
sudo apt install ros-$ROSDISTRO-tf-transformations
sudo apt install ros-$ROSDISTRO-xacro
sudo apt install ros-${ROS_DISTRO}-plotjuggler ros-${ROS_DISTRO}-plotjuggler-ros
sudo apt install python3-rosdep
rosdep install --from-paths src --ignore-src -r -y
sudo rosdep init 
rosdep update
```

## First Time Workspace Setup 
1. Open terminal either via SSH or natively 
1. Navigate to a directory you want to put your workspace, in my case I am using `~/Documents`
1. Create workspace `ws_imu` or a name of your choice 
1. Create `src` folder inside the workspace 
1. Place the `imu_rviz_visualization` package inside the `src` folder

## How to Run ROS Program 
### Run Natively 
Open terminal and navigate to the workspace folder `ws_imu` and run: 
```bash
bash ./src/imu_rviz_visualization/run_imu_visualization.sh
```

### Run Over SSH and Diplay Graphics 
1. Start `Xlaunch` > `Multiple windows` > `Next` > `Start no client` > `Next` > `Finish` 
1. In windows, open Ubuntu terminal 
1. Run `ssh -X user@remote_ip` (ex: `ssh -X sunrise@ubuntu)
1. Test if it's working, run `xeyes` in terminal 
1. Use the same command in [Run Natively](#run-natively)

## Verify Topics 
```bash
ros2 topic echo /imu/data_raw
ros2 topic echo /tf
```

## View Plots 
Run and select the `/imu/data_raw` topics 
```bash
ros2 run plotjuggler plotjuggler 
```


## Reference
- Imusensor Library: https://github.com/niru-5/imusensor


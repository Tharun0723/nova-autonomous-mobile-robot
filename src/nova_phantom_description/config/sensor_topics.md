# NOVA PHANTOM topics

| Function | Topic | Type |
|---|---|---|
| Velocity | `/cmd_vel` | `geometry_msgs/msg/Twist` |
| Odometry | `/odom` | `nav_msgs/msg/Odometry` |
| LiDAR | `/scan` | `sensor_msgs/msg/LaserScan` |
| RGB image | `/camera/image` | `sensor_msgs/msg/Image` |
| Depth image | `/camera/depth` | `sensor_msgs/msg/Image` |
| IMU | `/imu` | `sensor_msgs/msg/Imu` |
| Wheel states | `/joint_states` | `sensor_msgs/msg/JointState` |

The four proximity sensor frames are included. Their simulated ranging plugins are deferred to runtime validation.

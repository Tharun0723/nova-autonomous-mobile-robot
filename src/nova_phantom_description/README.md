# NOVA PHANTOM — ROS 2 Jazzy / Gazebo Harmonic

Extract this package into `~/nova_ws/src/nova_phantom_description`.

Build:
```bash
cd ~/nova_ws
source /opt/ros/jazzy/setup.bash
colcon build --symlink-install --packages-select nova_phantom_description
source install/setup.bash
```

Validate and display:
```bash
ros2 run xacro xacro src/nova_phantom_description/urdf/nova_phantom.urdf.xacro -o /tmp/nova_phantom.urdf
check_urdf /tmp/nova_phantom.urdf
ros2 launch nova_phantom_description display.launch.py
```

Gazebo:
```bash
ros2 launch nova_phantom_description gazebo.launch.py
```

Visual meshes are shipped in `meshes/` and referenced with `package://` URIs. The display launch uses
`ParameterValue(..., value_type=str)` for ROS 2 Jazzy. Runtime plugin, sensor and physics validation
must be performed on the target ROS/Gazebo installation.

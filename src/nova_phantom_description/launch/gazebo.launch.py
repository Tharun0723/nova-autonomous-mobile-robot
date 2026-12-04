from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription, TimerAction
from launch.substitutions import PathJoinSubstitution, Command
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch_ros.actions import Node
from launch_ros.substitutions import FindPackageShare
from launch_ros.parameter_descriptions import ParameterValue

def generate_launch_description():
    world = PathJoinSubstitution([FindPackageShare('nova_phantom_description'), 'worlds', 'nova_test_world.sdf'])
    xacro_file = PathJoinSubstitution([FindPackageShare('nova_phantom_description'), 'urdf', 'nova_phantom.urdf.xacro'])
    robot_description = ParameterValue(Command(['xacro ', xacro_file]), value_type=str)
    gazebo = IncludeLaunchDescription(PythonLaunchDescriptionSource(PathJoinSubstitution([
        FindPackageShare('ros_gz_sim'), 'launch', 'gz_sim.launch.py'])),
        launch_arguments={'gz_args': ['-r ', world]}.items())
    rsp = Node(package='robot_state_publisher', executable='robot_state_publisher',
               parameters=[{'robot_description': robot_description, 'use_sim_time': True}], output='screen')
    spawn = Node(package='ros_gz_sim', executable='create',
                 arguments=['-name','nova_phantom','-topic','robot_description','-x','0','-y','0','-z','0.02'], output='screen')
    bridge = Node(package='ros_gz_bridge', executable='parameter_bridge', arguments=[
        '/clock@rosgraph_msgs/msg/Clock[gz.msgs.Clock',
        '/cmd_vel@geometry_msgs/msg/Twist]gz.msgs.Twist',
        '/odom@nav_msgs/msg/Odometry[gz.msgs.Odometry',
        '/scan@sensor_msgs/msg/LaserScan[gz.msgs.LaserScan',
        '/imu@sensor_msgs/msg/Imu[gz.msgs.IMU',
        '/camera/image@sensor_msgs/msg/Image[gz.msgs.Image',
        '/camera/depth@sensor_msgs/msg/Image[gz.msgs.Image'], output='screen')
    return LaunchDescription([gazebo, rsp, TimerAction(period=3.0, actions=[spawn]), bridge])

from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():
    return LaunchDescription([
        Node(
            package='tron1_ctrl_ros2',
            executable='tron1_node',
            name='tron1_node',
            output='screen',
            parameters=[
                {'server_uri': 'ws://10.192.1.2:5000'},
                # {'accid': 'PF_TRON1A_xxx'}, # Optional, if not provided, it will be auto-discovered
                {'max_linear_x': 1.0},
                {'max_linear_y': 1.0},
                {'max_angular_z': 1.0}
            ]
        )
    ])

from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import LaunchConfiguration, PathJoinSubstitution
from launch_ros.substitutions import FindPackageShare


def generate_launch_description():

    use_sim_time = LaunchConfiguration('use_sim_time')
    visual_odometry = LaunchConfiguration('visual_odometry')
    rviz = LaunchConfiguration('rviz')
    rtabmap_viz = LaunchConfiguration('rtabmap_viz')

    rtabmap_launch = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            PathJoinSubstitution([
                FindPackageShare('rtabmap_launch'),
                'launch',
                'rtabmap.launch.py'
            ])
        ),
        launch_arguments={
            'frame_id': 'base_link',
            'map_frame_id': 'map',

            # Use the camera's existing RGB-D topics.
            'rgb_topic': '/camera/camera/color/image_raw',
            'depth_topic': '/camera/camera/aligned_depth_to_color/image_raw',
            'camera_info_topic': '/camera/camera/color/camera_info',

            'rgbd_sync': 'true',

            # First hardware milestone: RTAB-Map visual odometry.
            'visual_odometry': visual_odometry,
            'icp_odometry': 'false',

            # No LaserScan in the first mapping test.
            'subscribe_scan': 'false',
            'subscribe_scan_cloud': 'false',

            'use_sim_time': use_sim_time,
            'rviz': rviz,
            'rtabmap_viz': rtabmap_viz,
        }.items()
    )

    return LaunchDescription([
        DeclareLaunchArgument(
            'use_sim_time',
            default_value='false',
            description='Use simulation time.'
        ),

        DeclareLaunchArgument(
            'visual_odometry',
            default_value='true',
            description='Enable RTAB-Map visual odometry.'
        ),

        DeclareLaunchArgument(
            'rviz',
            default_value='true',
            description='Launch RViz.'
        ),

        DeclareLaunchArgument(
            'rtabmap_viz',
            default_value='true',
            description='Launch RTAB-Map visualization.'
        ),

        rtabmap_launch,
    ])

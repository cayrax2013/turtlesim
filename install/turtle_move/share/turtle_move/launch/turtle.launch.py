from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():
    return LaunchDescription([
        # 1. Запускаем ноду с черепашашкой
        Node(
            package='turtlesim',
            executable='turtlesim_node',
            name='turtlebot'
        ),
        
        # 2. Запускаем нашу ноду для управления черепашкой
        Node(
            package='turtle_move', # Имя пакета (папки с программой)
            executable='turtle_move', # Имя исполняемого файла (команды)
            name='turtle_node' # Имя ноды в системе
        ),
    ])
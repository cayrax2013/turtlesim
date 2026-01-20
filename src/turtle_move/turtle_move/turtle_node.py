#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist
import time


class TurtleNode(Node):
    def __init__(self):
        super().__init__('turtle_node')
        self.publisher = self.create_publisher(Twist, '/turtle1/cmd_vel', 10)

    def draw_square(self):
        for i in range(4):
            # Вперёд на 2 клетки
            msg = Twist()
            msg.linear.x = 2.0
            self.publisher.publish(msg)
            time.sleep(2)
            
            #  Поворот на 90°
            msg = Twist()
            msg.angular.z = 1.57  # 90° в радианах
            self.publisher.publish(msg)
            time.sleep(1)



def main():
    rclpy.init()
    node = TurtleNode()
    time.sleep(1)
    node.draw_square()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        print('Нода выключена')
    finally:
        node.destroy_node()
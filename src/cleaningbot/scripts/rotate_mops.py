#!/usr/bin/env python3

import rclpy
from rclpy.node import Node
from std_msgs.msg import Float64MultiArray


class MopRotate(Node):

    def __init__(self):
        super().__init__('mop_rotate')

        self.pub = self.create_publisher(
            Float64MultiArray,
            '/velocity_controller/commands',
            10)

        self.timer = self.create_timer(0.05, self.rotate)

    def rotate(self):
        msg = Float64MultiArray()

        # Right mop , Left mop
        msg.data = [15.0, -15.0]

        self.pub.publish(msg)


def main(args=None):

    rclpy.init(args=args)

    node = MopRotate()

    rclpy.spin(node)

    node.destroy_node()

    rclpy.shutdown()


if __name__ == '__main__':
    main()

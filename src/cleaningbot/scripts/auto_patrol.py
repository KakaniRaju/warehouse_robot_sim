#!/usr/bin/env python3

import rclpy
from rclpy.node import Node
from sensor_msgs.msg import LaserScan
from geometry_msgs.msg import Twist


class AutoPatrol(Node):

    def __init__(self):
        super().__init__('auto_patrol')

        # Publisher
        self.cmd_pub = self.create_publisher(
            Twist,
            '/cmd_vel',
            10
        )

        # Subscriber
        self.scan_sub = self.create_subscription(
            LaserScan,
            '/scan',
            self.scan_callback,
            10
        )

        self.get_logger().info("Auto Patrol Started")

    def scan_callback(self, msg):

        # Get only valid laser readings from the front
        valid_ranges = []

        for r in msg.ranges[170:190]:
            if msg.range_min < r < msg.range_max:
                valid_ranges.append(r)

        if len(valid_ranges) == 0:
            self.get_logger().info("No valid laser data")
            return

        front = min(valid_ranges)

        self.get_logger().info(f"Front distance = {front:.2f}")

        twist = Twist()

        # Obstacle detected
        if front < 0.8:
            self.get_logger().info("TURNING LEFT")
            twist.linear.x = 0.0
            twist.angular.z = 0.6

        # Path is clear
        else:
            self.get_logger().info("MOVING FORWARD")
            twist.linear.x = 0.4
            twist.angular.z = 0.0

        self.cmd_pub.publish(twist)


def main(args=None):

    rclpy.init(args=args)

    node = AutoPatrol()

    try:
        rclpy.spin(node)

    except KeyboardInterrupt:
        pass

    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()

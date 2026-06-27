#!/usr/bin/env python3

import rclpy
from rclpy.node import Node
from rclpy.action import ActionClient

from geometry_msgs.msg import PoseStamped
from nav2_msgs.action import NavigateThroughPoses


class CoverageCleaner(Node):

    def __init__(self):
        super().__init__("coverage_cleaner")

        self.client = ActionClient(
            self,
            NavigateThroughPoses,
            "/navigate_through_poses"
        )

        self.get_logger().info("Waiting for NavigateThroughPoses server...")

        self.client.wait_for_server()

        self.get_logger().info("Connected!")

        goal = NavigateThroughPoses.Goal()

        waypoints = [

            (0.2, 0.0),

            (1.0, 0.0),

            (1.0, 1.0),

            (0.2, 1.0)

        ]

        for x, y in waypoints:

            pose = PoseStamped()

            pose.header.frame_id = "map"

            pose.pose.position.x = x
            pose.pose.position.y = y
            pose.pose.orientation.w = 1.0

            goal.poses.append(pose)

        self.get_logger().info("Sending coverage path...")

        self.future = self.client.send_goal_async(
            goal,
            feedback_callback=self.feedback_callback
        )

        self.future.add_done_callback(self.goal_response_callback)

    def feedback_callback(self, feedback):

        fb = feedback.feedback

        self.get_logger().info(
            f"Remaining waypoints: {fb.number_of_poses_remaining}"
        )

    def goal_response_callback(self, future):

        goal_handle = future.result()

        if not goal_handle.accepted:
            self.get_logger().error("Goal rejected")
            return

        self.get_logger().info("Goal accepted")

        result_future = goal_handle.get_result_async()

        result_future.add_done_callback(self.result_callback)

    def result_callback(self, future):

        self.get_logger().info("Coverage finished!")

        rclpy.shutdown()


def main():

    rclpy.init()

    node = CoverageCleaner()

    rclpy.spin(node)


if __name__ == "__main__":
    main()

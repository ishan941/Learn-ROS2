import random

import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32


class DistancePublisher(Node):
    def __init__(self) -> None:
        super().__init__("distance_publisher")

        self.publisher = self.create_publisher(
            Float32,
            "/ultrasonic/distance",
            10,
        )

        self.timer = self.create_timer(1.0, self.publish_distance)

        self.get_logger().info("Distance publisher started")

    def publish_distance(self) -> None:
        distance = random.uniform(5.0, 100.0)

        message = Float32()
        message.data = float(distance)

        self.publisher.publish(message)

        self.get_logger().info(
            f"Published distance: {message.data:.2f} cm"
        )


def main(args=None) -> None:
    rclpy.init(args=args)

    node = DistancePublisher()

    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == "__main__":
    main()
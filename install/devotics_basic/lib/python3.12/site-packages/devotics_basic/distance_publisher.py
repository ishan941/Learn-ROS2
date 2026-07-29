import random

import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32

#Create a new class
class DistancePublisher(Node):
# __init__ is a constructor method that runs automatically when we create the node object.
    def __init__(self) -> None:

        #Super() is used to call the constructor of the parent class (Node) and initialize the node with a name.
        super().__init__("distance_publisher")

#self ==> This
#self.publisher ==> this.publisher
#It saves the publisher object in the self.publisher attribute, so we can use it later to publish message.
        self.publisher = self.create_publisher(
            Float32,
            "/ultrasonic/distance",
            10,
        )
#It creates a timer that calls the publish_distance method every 1 second (1.0 seconds).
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
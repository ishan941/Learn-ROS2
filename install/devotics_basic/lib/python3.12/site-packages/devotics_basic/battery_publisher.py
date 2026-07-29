

import rclpy

from rclpy.node import Node
from std_msgs.msg import Float32



class BatteryPublisher(Node):

    def __init__(self):
        super().__init__('battery_publisher')

        self.publisher = self.create_publisher(
            Float32,
            '/battery/percentage',
            10
        )


#store the current battery valie inside this obkect.
        self.battery_percentage = 100.0

        self.timer = self.create_timer(2.0, self.publish_battery)

        self.get_logger().info("Battery Publisher Started")

    def publish_battery(self):

        message = Float32()

        message.data = float(self.battery_percentage)

        self.publisher.publish(message)

        self.get_logger().info(
            f"Published battery percentage: {message.data:.1f}%"
        )



# -= ==> This method is called every 2 seconds by the timer. It decreases the battery percentage by 2% each time it is called. If the battery percentage drops below 0%, it resets it back to 100%.
        self.battery_percentage -= 2.0

        if self.battery_percentage < 0.0:
            self.battery_percentage = 100.0


def main(args=None):
    rclpy.init(args=args)

    node = BatteryPublisher()

    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == "__main__":
    main()
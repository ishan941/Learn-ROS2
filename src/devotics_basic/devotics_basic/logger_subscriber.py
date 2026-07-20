

import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32


class LoggerSubscriber(Node):
    def __init__(self):
        super().__init__('logger_subscriber')

        self.subscription = self.create_subscription(
            Float32,
            '/ultrasonic/distance',
            self.logger_callback,
            10
        )
    
        self.get_logger().info('Logger subscriber started')
                               

    def logger_callback(self, msg):
        
        distance = msg.data

        self.get_logger().info(
            f"LOG -> Distance = {distance:.2f} cm"
        )

def main(args=None):
    rclpy.init(args=args)
    node = LoggerSubscriber()

    rclpy.spin(node)

    node.distroy_node()
    rclpy.shutdown()


if __name__ == "__main__":
    main()

        
# Import the main ROS 2 Python library.
# rclpy allows Python programs to communicate with ROS 2.
import rclpy


# Import the Node class.
# Every ROS 2 Python node is normally created by inheriting from Node.
from rclpy.node import Node


# Import the Float32 message type.
# Float32 is used because the distance value contains decimal numbers,
# such as 25.45 cm or 80.12 cm.
from std_msgs.msg import Float32


# Create a new class called DistanceSubscriber.
# It inherits from the ROS 2 Node class.
class DistanceSubscriber(Node):

    # __init__ runs automatically when we create the node object.
    def __init__(self):

        # Initialize the parent Node class.
        # 'distance_subscriber' becomes the ROS 2 node name.
        super().__init__('distance_subscriber')

        # Create a subscriber.
        self.subscription = self.create_subscription(

            # The message type this subscriber expects.
            Float32,

            # The topic this subscriber listens to.
            '/ultrasonic/distance',

            # The callback function ROS should run
            # whenever a new message arrives.
            self.distance_callback,

            # Queue size.
            # ROS can temporarily store up to 10 incoming messages
            # if the subscriber cannot process them immediately.
            10
        )

        # Print a message when the subscriber starts successfully.
        self.get_logger().info('Distance subscriber started')

    # This is the callback function.
    # ROS automatically calls this function whenever
    # a new message arrives on /ultrasonic/distance.
    def distance_callback(self, msg):

        # The Float32 value is stored inside msg.data.
        distance = msg.data

        # Print the received distance.
        # :.2f means show only two digits after the decimal point.
        self.get_logger().info(
            f'Received distance: {distance:.2f} cm'
        )


# The main function starts the ROS 2 program.
def main(args=None):

    # Initialize ROS 2 communication.
    # This must happen before creating ROS nodes.
    rclpy.init(args=args)

    # Create an object of the DistanceSubscriber class.
    # This starts the distance_subscriber node.
    node = DistanceSubscriber()

    try:
        # Keep the node running.
        # spin() waits for incoming messages and executes callbacks.
        rclpy.spin(node)

    # This runs when we stop the program using Ctrl+C.
    except KeyboardInterrupt:
        pass

    finally:
        # Destroy the node and release its resources.
        node.destroy_node()

        # Shut down ROS 2 communication safely.
        rclpy.shutdown()


# This checks whether this file is being run directly.
# If it is, Python calls the main() function.
if __name__ == '__main__':
    main()
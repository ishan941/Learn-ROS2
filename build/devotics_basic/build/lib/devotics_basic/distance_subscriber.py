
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



#Create a new class called DistanceSubscriber that inherits from the Node class.
class DistanceSubscriber(Node):



    #__init__ method is a special method in python classes that is automatically called when a new instance of the class in created. It is used to initialize the attributes of the class and set up any necessary resources or configurations.

    # it runs automatically when we create the node object.
    def __init__(self):


        # Initialize the parent Node class with the name "distance_subscriber".
        super().__init__("distance_subscriber")

        #Create a subscriber.
        self.subscription = self.create_subscription(

            # The message type is Float32, which is used to represent the distance value.
            Float32,

            # The topic this subscriber listens to.
            '/ultrasonic/distance',

            # The callback function ROS shuld run
            # wheneve a new message is received on the topic.
            self.distance_callback,

            # Queue size.
            # ROS can temporarily store up to 10 incoming messages
            # if the subscriber cannot process them immediately.
            10
        )

        # Print a log message when the subscriber is started.
        self.get_logger().info('Distance subscriber started')

        # This is a callback function 
        # ROs automatically calls this function
        # whenever a new message is arrived on /ultrasonic/distance topic.

        def distance_callback(self,msg):

            # Extract the distance value from the recieved message.
            distance = msg.data

            # print the recieved distance
            # :.2f means show only two digits after the decimal point.
            self.get_logger().info(
                f'Recieved distance: {distance:.2f} cm'
            )


# The main function starts the Ros 2 program,

def main(args=None):



    # Initialize Ros 2 Communication.
    # This is necessary to set up the ROS 2 environment and prepare the node for communication with other nodes in the ROS 2 networks.
    rclpy.init(args=args)


    # Create an instance of the DistanceSubscriber class, which represents the subscriber node.
    node = DistanceSubscriber()


    try:
        # keep the code running 
        # Spin() waits for incoming massage and executes callback function.
        rclpy.spin(node)



    # This runs when we stop the program using Ctrl + c.
    except KeyboardInterrupt:
        pass

    finally:


        # Destroy the node when the program is stopped.
        node.destroy_node()

        rclpy.shutdown()



# This is a common python idiom that checks if the script is being run directly 
# If it is , python classs the main( function. If the script is being imported as a module, the main function will not be called.)
if __name__ == '__main__':
    main()
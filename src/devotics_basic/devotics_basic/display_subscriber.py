#rclpy is the ROS2 client library for python. It provides the necessary tools and functions to create ROS2 nodes, publishers, subscribers, services, and other communication mechanisms in Python.


import rclpy


#The Node class is the base class for creating ROS2 nodes in Python. It provides methods for creating publishers, subscribers, services, and other ROS2 communication mechanisms.
from rclpy.node import Node
#The Float32 class is a message type provided by the std_msgs package in ROS2. It represents a single-precision floating-point number and is commonly used for transmitting numerical data between nodes.
from std_msgs.msg import Float32


class DisplaySubscriber(Node):
    def __init__(self):


#Super() is a built-in function in Python that allows you to call methods from a parent class. In this case, it is used to call the constructor of the Node class, which initializes the ROS2 node with the name 'display_subscriber'.
        super().__init__('display_subscriber')

#self.subscription is an instance variable 
#self.create_subscription() is a method provided by the Node class that creates a subscription to a specific topic. 
        self.distance_subscription = self.create_subscription(
            #  It takes four arguments: the message type (Float32), the topic name ('/ultrasonic/distance'), the callback function (self.display_callback), and the queue size (10).
            Float32,
            '/ultrasonic/distance',
            self.display_callback,
            10
        )

        self.battery_subscription = self.create_subscription(
             Float32,
             '/battery/percentage',
             self.battery_callback,
             10
        )

        self.get_logger().info('Display subscriber started')


    def display_callback(self, message):
            distance = message.data

            self.get_logger().info( 
                #f == formatting string
                f'OLED DISPLAY --> Distance: {distance:.2f} cm'
            )

    def battery_callback(self,message):
            battery_percentage = message.data

            self.get_logger().info(
                f'OLED Battery --> Battery Percentage: {battery_percentage:.1f}%'
            )

# def == defines a function in python.
# args=None is a parameter that allows passing command-line arguments to the main function. If no arguments are provided, it defaults to None.
def main(args=None):


#rclpy.init = initializes the ROS2 client library and prepares it for use. It must be called before creating any ROS2 nodes or performing any ROS2 operations.
    rclpy.init(args=args)

    node = DisplaySubscriber()
    try:
        #spine = keeps the node alive.
        rclpy.spin(node)

# except => handles exceptions that may occur during the execution of the code within the try block.

# keyboardInterrupt => is a specific exception that is raised when the user interrupts the program execution by pressing Ctrl+C in the terminal. It allows for graceful termination of the program.
    except KeyboardInterrupt:
# pass => is a placeholder statement in Python that does nothing. 
        pass

    finally:
        node.destroy_node()
        rclpy.shutdown()



# __name__ ==> is a special build-in variable in python that represents the name of the current module.

# __main__ ==> is a special value assigned to the __name__variable when a python script is executed directly.
if __name__ == '__main__':
    main()


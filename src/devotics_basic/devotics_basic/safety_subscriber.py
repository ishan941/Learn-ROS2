import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32


class SafetySubscriber(Node):

    def __init__(self):
        # Create the ROS 2 node named safety_subscriber
        super().__init__('safety_subscriber')

        #Declare ROS parameter with default values.

        #Stop_distance:
        # If the obstacnle is closer than this value, print STOP.

        self.declare_parameter('stop_distance',20.0)

        #Warning distance:
        #if the obstacle is between stopd_distance and this value, Print WARNING.
        self.declare_parameter('warning_distance', 50.0)

        #robot_name
        # This idenftifes which robot is producing the safety message. 
        self.declare_parameter('robot_name', 'Devotics Rover')


        # Subscribe to the same distance topic
        self.subscription = self.create_subscription(
            Float32,                       # Message type
            '/ultrasonic/distance',        # Topic name
            self.safety_callback,          # Callback function
            10                             # Queue size
        )

        # Read the initial paraeter value

        stop_distance = self.get_parameter('stop_distance').value

        warning_distance = self.get_parameter('warning_distance').value

        robot_name = self.get_parameter('robot_name').value

        #print node configuration when it starts

        self.get_logger().info(
            f'{robot_name} Safety Subscriber Started'
        )

        self.get_logger().info(
            f'Stop distance: {stop_distance:.2f} cm'
        )

        self.get_logger().info(
            f'Warning distance: {warning_distance:.2f} cm'
        )

    def safety_callback(self, msg):
        # Read the distance value from the message
        distance = msg.data

        #Read the latest parameter values.
        # We read them inside the callback so terminla changes cna take effect.
        stop_distance = self.get_parameter(
            'stop_distance'
        ).value

        warning_distance = self.get_parameter(
            'warning_distance'
        ).value

        robot_name = self.get_parameter(
            'robot_name'
        ).value

        #Make a safety decison using the parameters
        if distance < stop_distance:

            self.get_logger().error(
                f'{robot_name}: STOP!'
                f' Distance = {distance:.2f} cm'
            )

        elif distance < warning_distance:

            self.get_logger().warn(
                f'{robot_name}: WARNING!'
                f' Distance = {distance:.2f} cm'
            )

        else :
            self.get_logger().info(
                f'{robot_name}: SAFE --'
                f' Distance = {distance:.2f} cm'
            
            )


def main(args= None):
    # INitialize ROS2
    rclpy.init(args=args)

    #Create the safetly subscriber node 
    node = SafetySubscriber()

    try:
         # Keep the node running and process callbacks
        rclpy.spin(node)

    except KeyboardInterrupt:
        # Allows Ctrl+C to stop the node without showing an error
        pass

    finally:
        # Clean up the node
        node.destroy_node()

        # Shut down ROS 2
        rclpy.shutdown()


if __name__ == '__main__':
    main()
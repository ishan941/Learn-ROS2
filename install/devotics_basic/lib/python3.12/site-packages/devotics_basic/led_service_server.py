#Import ROS2 

import rclpy
from rclpy.node import Node
from std_srvs.srv import Trigger


class LedServiceServer(Node):
    def __init__(self):
        super().__init__('led_service_server')


        #Create a service
        self.service = self.create_service(
            Trigger,  #Service type
            'toggle_led',  #Service name
            self.toggle_led_callback #Callback function
        )

        # VAriable to remember LED state
        self.led_state = False

        self.get_logger().info("LED Service Server Started")

    # This callback runs whenever a client sends a request
    def toggle_led_callback(self, request, response):

        #Toggle LED state
        self.led_state = not self.led_state


        if self.led_state:
            response.success = True
            response.message = "LED turned ON"

            self.get_logger().info("LED ON")

        else:
            response.success = True
            response.message = "LED turned OFF"

            self.get_logger().info("LED OFF")

        return response
    

def main(args=None):
    rclpy.init(args=args)

    node = LedServiceServer()

    rclpy.spin(node)

    node.destroy_node()

    rclpy.shutdown()


if __name__ == "__main__":
    main()
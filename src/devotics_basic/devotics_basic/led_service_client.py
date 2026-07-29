#import ROS2 python Library

import rclpy

#Import Node class from rcply.node module
from rclpy.node import Node

#import the same serive type used by the server
from std_srvs.srv import Trigger


class LedServiceClient(Node):
    def __init__(self):

        #Initialize the Node with a name 
        super().__init__('led_service_client')

        #Create a client for the /toggle_led Service

        #self is the client object that will be used to send requests to the 
        
        self.client = self.create_client(
            Trigger,
            'toggle_led'
        )


        # Wait until the service is available
        while not self.client.wait_for_service(timeout_sec=1.0):
            self.get_logger().info("Wait for LED service...")

    # Create an empty trigger request
        self.request = Trigger.Request()


    def send_request(self):
        #Send The request asynchronously

        self.future = self.client.call_async(self.request)


        # Wait until the response arrivers

        rclpy.spin_until_future_complete(self, self.future)

        # Return the response

        return self.future.result()
    


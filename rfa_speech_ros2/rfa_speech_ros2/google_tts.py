#!/usr/bin/env python
#
# RobotForAll www.robotforall.net
#
# Authors: Jeffrey Tan <i@jeffreytan.org>

import rclpy
from rclpy.node import Node

from std_msgs.msg import String

from gtts import gTTS
import os


class GoogleTTS(Node):

    def __init__(self):
        super().__init__('google_tts')
        self.subscription = self.create_subscription(
            String,
            'input',
            self.listener_callback,
            10)
        self.subscription  # prevent unused variable warning
        print(">>> Waiting for input text...")

    def listener_callback(self, msg):
        self.get_logger().info(f"Input: {msg.data}")
        
        text = msg.data
        tts = gTTS(text, lang="en-US")
    
        tts.save("speech.mp3")
        os.system("mpg321 speech.mp3")
        os.remove("speech.mp3")


def main(args=None):
    rclpy.init(args=args)

    google_tts = GoogleTTS()

    rclpy.spin(google_tts)

    # Destroy the node explicitly
    # (optional - otherwise it will be done automatically
    # when the garbage collector destroys the node object)
    google_tts.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
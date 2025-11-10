#!/usr/bin/env python
#
# RobotForAll www.robotforall.net
#
# Authors: Jeffrey Tan <i@jeffreytan.org>

import rclpy
from rclpy.node import Node

from std_msgs.msg import String

import speech_recognition as sr


class GoogleSR(Node):

    def __init__(self):
        super().__init__('google_sr')
        self.publisher = self.create_publisher(String, 'result', 10)

        while rclpy.ok():
            # obtain audio from the microphone
            r = sr.Recognizer()
       
            with sr.Microphone() as source:
                print(">>> Say something!")
                #audio = r.listen(source)
                audio = r.record(source, duration=5)
                
            # recognize speech using Google Speech Recognition
            try:
                result = r.recognize_google(audio, language="en-US")
                print("SR result: " + result)
                message = String()
                message.data = result
                self.publisher.publish(message)
            except sr.UnknownValueError:
                print("SR could not understand audio")
            except sr.RequestError as e:
                print("Could not request results from Google Speech Recognition service; {0}".format(e))


def main(args=None):
    rclpy.init(args=args)

    google_sr = GoogleSR()

    # Destroy the node explicitly
    # (optional - otherwise it will be done automatically
    # when the garbage collector destroys the node object)
    google_sr.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
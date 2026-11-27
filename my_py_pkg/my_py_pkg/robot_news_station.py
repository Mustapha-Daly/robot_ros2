#!/usr/bin/env python3
import rclpy
from rclpy.node import Node

class RobotNewsStationNode(Node): 
    
    def __init__(self):
        super().__init__("node_news_station") 



def main(args=None):
    rclpy.init(args=args)
    node= MyNode() #MODIFY NAME
    rclpy.spin(node)
    rclpy.shutdown()

if __Name__ == "__main__" 
    main()
import rclpy
from rclpy.node import Node
from test01_msgs.msg import TwoInts
import random

class FirstPub(Node):
    def __init__(self):
        super().__init__("pub_node")
        self.publisher_ = self.create_publisher(TwoInts, "sum_topic", 10)
        self.timer = self.create_timer(1.0, self.timer_callback)

    def timer_callback(self):
        msg = TwoInts()
        msg.a = random.randint(1, 10)
        msg.b = random.randint(1, 10)
        self.publisher_.publish(msg)
        self.get_logger().info(f"发布: a={msg.a}, b={msg.b}")

def main(args=None):
    rclpy.init(args=args)
    node = FirstPub()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == "__main__":
    main()

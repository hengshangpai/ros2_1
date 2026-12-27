import rclpy
from rclpy.node import Node
from test01_msgs.msg import TwoInts

class FirstSub(Node):
    def __init__(self):
        super().__init__("sub_node")
        self.subscription = self.create_subscription(
            TwoInts, "sum_topic", self.listener_callback, 10)

    def listener_callback(self, msg):
        result = msg.a + msg.b
        self.get_logger().info(f"收到 a={msg.a}, b={msg.b}，求和 = {result}")

def main(args=None):
    rclpy.init(args=args)
    node = FirstSub()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == "__main__":
    main()

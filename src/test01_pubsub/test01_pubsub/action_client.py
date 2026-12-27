import sys
import rclpy
from rclpy.node import Node
from rclpy.action import ActionClient
from test01_msgs.action import CountUp

class ActionClientNode(Node):
    def __init__(self, enable_cancel=False):
        super().__init__('counter_action_client')
        self._action_client = ActionClient(self, CountUp, 'count_up')
        self._goal_handle = None

        self.enable_cancel = enable_cancel

    def send_goal(self, target):
        self.get_logger().info('等待 Action 服务上线...')
        self._action_client.wait_for_server()
        
        goal_msg = CountUp.Goal()
        goal_msg.target = target
        
        self.get_logger().info(f'发送目标请求: 计数到 {target}')
        self._send_goal_future = self._action_client.send_goal_async(
            goal_msg, 
            feedback_callback=self.feedback_callback
        )
        self._send_goal_future.add_done_callback(self.goal_response_callback)

    def goal_response_callback(self, future):
        goal_handle = future.result()
        if not goal_handle.accepted:
            self.get_logger().error('目标被服务端拒绝！')
            rclpy.shutdown()
            return

        self._goal_handle = goal_handle
        self.get_logger().info('目标已被服务端接受，开始执行...')
        self._get_result_future = goal_handle.get_result_async()
        self._get_result_future.add_done_callback(self.get_result_callback)

    def feedback_callback(self, feedback_msg):
        feedback = feedback_msg.feedback
        self.get_logger().info(f'收到进度反馈: 当前数到 {feedback.current_count}')

        if self.enable_cancel and feedback.current_count == 3:
            self.get_logger().warn('触发取消条件...')
            self._goal_handle.cancel_goal_async()

    def get_result_callback(self, future):
        status = future.result().status
        result = future.result().result
        
        if status == 4:
            self.get_logger().info(f'任务成功完成！最终结果: {result.final_count}')
        elif status == 6:
            self.get_logger().warn(f'任务已被取消！取消前计数: {result.final_count}')
        else:
            self.get_logger().error(f'任务被服务端中止！状态码: {status}')
            
        rclpy.shutdown()

def main(args=None):
    rclpy.init(args=args)
    

    enable_cancel = '--cancel' in sys.argv

    target = 5 # 默认值
    for arg in sys.argv[1:]:
        if not arg.startswith('--'):
            target = int(arg)
            break
            
    node = ActionClientNode(enable_cancel=enable_cancel)
    node.send_goal(target)
    
    rclpy.spin(node)

if __name__ == '__main__':
    main()
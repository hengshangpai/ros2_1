import rclpy
from rclpy.node import Node
from rclpy.action import ActionServer, CancelResponse, GoalResponse
from rclpy.executors import MultiThreadedExecutor
from rclpy.task import Future
from test01_msgs.action import CountUp

def async_sleep(node, sec):
    """使用 ROS 2 定时器实现的异步休眠，避免阻塞 Executor"""
    fut = Future()
    timer = None
    def done():
        fut.set_result(None)
        node.destroy_timer(timer)
    timer = node.create_timer(sec, done)
    return fut

class ActionServerNode(Node):
    def __init__(self):
        super().__init__('counter_action_server')
        self._action_server = ActionServer(
            self,
            CountUp,
            'count_up',
            execute_callback=self.execute_callback,
            goal_callback=self.goal_callback,
            cancel_callback=self.cancel_callback
        )
        self.get_logger().info('Action 计数器服务端已启动')

    def goal_callback(self, goal_request):
        if goal_request.target <= 0:
            self.get_logger().warn(f'拒绝非法目标: {goal_request.target}')
            return GoalResponse.REJECT
        self.get_logger().info(f'接受目标: target={goal_request.target}')
        return GoalResponse.ACCEPT

    def cancel_callback(self, goal_handle):
        self.get_logger().warn('收到取消请求...')
        return CancelResponse.ACCEPT

    async def execute_callback(self, goal_handle):
        target = goal_handle.request.target
        feedback_msg = CountUp.Feedback()
        
        for i in range(1, target + 1):
            if goal_handle.is_cancel_requested:
                goal_handle.canceled()
                self.get_logger().info('任务已取消')
                return CountUp.Result(final_count=i-1)

            feedback_msg.current_count = i
            goal_handle.publish_feedback(feedback_msg)
            self.get_logger().info(f'当前进度: {i}/{target}')
            

            await async_sleep(self, 1.0)

        goal_handle.succeed()
        result = CountUp.Result()
        result.final_count = target
        return result

def main(args=None):
    rclpy.init(args=args)
    node = ActionServerNode()
    executor = MultiThreadedExecutor()
    executor.add_node(node)
    try:
        executor.spin()
    finally:
        node.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()
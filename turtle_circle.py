import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist

class TurtleSquare(Node):
    def __init__(self):
        super().__init__('turtle_square')
        self.publisher = self.create_publisher(Twist, '/turtle1/cmd_vel', 10)
        self.timer = self.create_timer(0.1, self.move_turtle)
        self.step = 0
        self.count = 0

    def move_turtle(self):
        msg = Twist()

        if self.step < 8:
            if self.step % 2 == 0:
                msg.linear.x = 1.0
            else:
                msg.angular.z = 1.5708

            self.count += 1

            if self.count >= 10:
                self.count = 0
                self.step += 1
        else:
            self.timer.cancel()
            self.get_logger().info('Square completed!')

        self.publisher.publish(msg)

def main(args=None):
    rclpy.init(args=args)
    node = TurtleSquare()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()

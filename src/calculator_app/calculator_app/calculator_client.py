import rclpy
from rclpy.node import Node
from example_interfaces.srv import AddTwoInts
import sys

class CalculatorClient(Node):
    def __init__(self):
        super().__init__('calculator_client')
        self.client = self.create_client(AddTwoInts, 'add_two_ints')
        while not self.client.wait_for_service(timeout_sec=1.0):
            self.get_logger().info('Serviço não disponível, esperando novamente...')
        self.req = AddTwoInts.Request()

    def send_request(self, a, b):
        self.req.a = a
        self.req.b = b
        self.future = self.client.call_async(self.req)
        rclpy.spin_until_future_complete(self, self.future)
        return self.future.result()

def main(args=None):
    rclpy.init(args=args)

    if len(sys.argv) != 3:
        print("Uso: ros2 run calculator_app calculator_client <num1> <num2>")
        return

    calculator_client = CalculatorClient()
    response = calculator_client.send_request(int(sys.argv[1]), int(sys.argv[2]))
    
    if response is not None:
        calculator_client.get_logger().info(
            f'Resultado de {sys.argv[1]} + {sys.argv[2]} = {response.sum}')
    else:
        calculator_client.get_logger().error('Falha ao chamar o serviço')

    calculator_client.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()

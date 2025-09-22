import rclpy
from rclpy.node import Node
from example_interfaces.srv import AddTwoInts

class CalculatorServer(Node):
    def __init__(self):
        super().__init__('calculator_server')
        self.srv = self.create_service(AddTwoInts, 'add_two_ints', self.add_two_ints_callback)

    def add_two_ints_callback(self, request, response):
        response.sum = request.a + request.b
        self.get_logger().info(f'Requisição recebida: a={request.a}, b={request.b}. Retornando soma: {response.sum}')
        return response

def main(args=None):
    rclpy.init(args=args)
    calculator_server = CalculatorServer()
    rclpy.spin(calculator_server)
    rclpy.shutdown()

if __name__ == '__main__':
    main()

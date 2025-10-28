import grpc
from src import calculator_pb2
from src import calculator_pb2_grpc


class DataFrame:

    def __init__(self, number):
        self.number = number
        channel = grpc.insecure_channel("localhost:50051")
        self.stub = calculator_pb2_grpc.CalculatorStub(channel)
        self.plan = []

    def sum(self, x: int) -> float | int:
        self.plan += [calculator_pb2.Operation(op='sum', args=x)]
        return self

    def times(self, x: int) -> float | int:
        self.plan += [calculator_pb2.Operation(op='times', args=x)]
        return self
    
    def divide(self, x: int) -> float | int:
        self.plan += [calculator_pb2.Operation(op='divide', args=x)]
        return self

    def minus(self, x: int) -> float | int:
        self.plan += [calculator_pb2.Operation(op='minus', args=x)]
        return self
    
    def show(self):
        plan = calculator_pb2.Plan(number=self.number, operations=self.plan)
        result = self.stub.ExecutePlan(plan)
        print(result.value)


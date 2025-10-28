import grpc
from concurrent import futures
from src import calculator_pb2, calculator_pb2_grpc
from src.server_calculator import Calculator

class CalculatorServicer(calculator_pb2_grpc.CalculatorServicer):
    def ExecutePlan(self, request, context):
        result = request.number
        for op in request.operations:
            if op.op == "sum":
                result = Calculator.sum(result, op.args)
            elif op.op == "minus":
                result = Calculator.minus(result, op.args)
            elif op.op == "times":
                result = Calculator.times(result, op.args)
            elif op.op == 'divide':
                result = Calculator.divide(result, op.args)

        return calculator_pb2.Result(value=result or 0.0)

server = grpc.server(futures.ThreadPoolExecutor(max_workers=5))
calculator_pb2_grpc.add_CalculatorServicer_to_server(CalculatorServicer(), server)
server.add_insecure_port("[::]:50051")

print("gRPC server 50051 portunda dinleniyor...")
server.start()
server.wait_for_termination()
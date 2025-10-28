## Install

```bash
pip install grpcio grpcio-tools
python -m grpc_tools.protoc -I. --python_out=. --grpc_python_out=. src/calculator.proto
```

RPC dağıtık sistemlerde driver'ın executor üzerinden task çalıştırmasını sağlayan şey. Burada çok basit düzeyde Spark Dataframe'e benzer bir şey yapılmıştır. Client tarafında yapılan istek server tarafından gerçekleştirilip sonuç client'a döndürülmüştür.

Burada gRPC kullanılmıştır ve gRPC serialize ve deserialize için protobuf kullanır. Protobuf verilerin binary format çeviren ve verilerin çok daha küçük boyutlu olmasını sağlayan bir araçtır.
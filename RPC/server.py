from xmlrpc.server import SimpleXMLRPCServer

def fact(n):
    factorial = 1
    for i in range(1, n+1):
        factorial *= i
    return factorial

server = SimpleXMLRPCServer(("127.0.0.1", 8000))
print("Server running on port 8000...")
server.register_function(fact, "fact")
server.serve_forever()
import xmlrpc.client

proxy=xmlrpc.client.ServerProxy("http://127.0.0.1:8000/")

n=int(input("Enter a number to Calculate Factorial:"))

factorial=proxy.fact(n)

print("Response from server . . . ")
print("Factorial of",n,"is", factorial)

def greet(name):
    return f"Hello, {name}!"

while True:
    name = input("Please enter your name (or type 'quit' to exit): ")
    if name == "quit":
        break
    print(greet(name))

#messages = [{"role": "user", "content": "Hi"}]
#print(messages[0]["content"])
while True:
    expression = input("Enter math expression (or type 'exit' to quit): ")
    if expression.lower() == 'exit':
        break
    try:
        result = eval(expression)
        print("Result:", result)
    except:
        print("Invalid expression")
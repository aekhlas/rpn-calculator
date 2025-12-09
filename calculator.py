# hard-coded values (as the assignment requires)
x = 5          # <left number>
y = 5          # <right number>
o = '+'        # <operation>

def evaluate(x, y):
    if o == '+':
        return x + y
    elif o == '-':
        return x - y
    elif o == '*':
        return x * y
    elif o == '/':
        return x / y
    else:
        return "Invalid operation"

# result stored in c
c = evaluate(x, y)
print(c)

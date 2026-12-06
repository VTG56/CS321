def hillclimbing(func, start, step=0.01, max_iter=1000):
    x = start
    fx = func(x)

    for i in range(max_iter):
        right = func(x+step)
        left = func(x-step)

        if right>fx and right>=left:
            x = x+step
            fx = right
        elif left>fx:
            x = x-step
            fx = left
        else:
            break
    return x, fx
#main
func_str = input("enter function of x")
func = lambda x:eval(func_str)
start = float(input("enter starting value:"))
x, value = hillclimbing(func, start)

print("maximum at ", x)
print("maxmimum value: ", value)
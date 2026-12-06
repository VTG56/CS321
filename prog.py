def minimax(node, depth, alpha, beta, is_max):
    if depth == 0:
        return node
    if is_max:
        best = float('-inf')
        for child in node:
            value = minimax(child, depth-1, alpha, beta, False)
            best = max(best, value)
            alpha = max(alpha, best)

            if alpha>=beta:
                break
        return best
    else:
        best = float('inf')
        for child in node:
            value = minimax(child, depth-1, alpha, beta, True)
            best = min(value, best)
            beta = min(best, beta)

            if alpha>=beta:
                break
        return best
def build_tree(values, depth):
    if depth==0:
        return values.pop(0)
    children = []
    for i in range(2):
        children.append(build_tree(values, depth-1))
    return children
#main
values = list(map(int, input("Enter leaf nodes:").split()))
depth = int(input("enter depth: "))

tree = build_tree(values, depth)

alpha = float('-inf')
beta = float('inf')

result = minimax(tree, depth, alpha, beta, True)

print("Evaluated Value: ", result)
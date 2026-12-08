def solve():
    try:
        no_var = int(input("Enter the number of variables: "))
        if no_var <= 0:
            print("Please enter a valid positive number of variables.")
            return
        A = []
        print("\nEnter the elements of matrix A row-wise:")
        for i in range(no_var):
            row = []
            for j in range(no_var):
                value = float(input(f"Enter A[{i+1}][{j+1}]: "))
                row.append(value)
            A.append(row)
        b = []
        print("\nEnter the elements of matrix b:")
        for i in range(no_var):
            value = float(input(f"Enter b[{i+1}]: "))
            b.append([value])
        epsilon = 0.00001
        max_iteration = 100000
        for i in range(no_var):
            if A[i][i] == 0:
                print("Diagonal element cannot be zero.")
                return
        x = [[0 for j in range(1)] for i in range(no_var)]
        converged = False
        # Jacobi Iteration
        for iteration in range(max_iteration):
            x_new = [[0 for j in range(1)] for i in range(no_var)]
            for i in range(no_var):
                sum = 0
                for j in range(no_var):
                    if i != j:
                        sum = sum + A[i][j] * x[j][0]
                x_new[i][0] = (b[i][0] - sum) / A[i][i]
            error = 0
            for i in range(no_var):
                if abs(x_new[i][0] - x[i][0]) > error:
                    error = abs(x_new[i][0] - x[i][0])
            x = x_new
            if error < epsilon:
                converged = True
                break
        print("\n---------- OUTPUT ----------")
        if converged:
            print("\nSolution:\n")
            for i in range(no_var):
                print(f"x{i + 1} = {x[i][0]:.6f}")
            print(f"\nNumber of iterations: {iteration + 1}")
            print(f"Final error: {error:.6f}")
        else:
            print("\nThe method did not converge.")
            print(f"Maximum iterations: {max_iteration}")
    except ValueError:
        print("Error: Please enter valid numeric values.")
# Main program
solve()

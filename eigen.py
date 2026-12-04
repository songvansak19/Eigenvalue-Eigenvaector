import numpy as np

# Change this matrix to calculate its eigenvalues and eigenvectors.
A = np.array([
        [4, 1], 
        [2, 3]
    ])

a, b = A[0]
c, d = A[1]

# Coefficients of lambda^2 - (a + d)*lambda + (a*d - b*c) = 0.
eigenvalues = np.roots([1, -(a + d), a * d - b * c]) # This returns: lambda_1 & lambda_2

print(f"Characteristic equation: ({a} - lambda) x ({d} - lambda) - {b} x {c} = 0")
print()

for i, eigenvalue in enumerate(eigenvalues):
    # From (a - lambda)*x + b*y = 0, set x = 1 and solve for y.
    x = 1
    # Take the first row of the matrix and multiply by
    # the unknown Eigenvector 'v' = Eigenvalue x that unknown Eigenvector.
    y = (eigenvalue - a) * x / b

    print(f"Eigenvalue {i + 1}: {eigenvalue}")
    print(f"Eigenvector: ({x}, {y})\n")

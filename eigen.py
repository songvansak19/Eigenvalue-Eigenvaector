import numpy as np

# Change this matrix to calculate its eigenvalues and eigenvectors.
A = np.array([[4, 1], [2, 3]])

a, b = A[0]
c, d = A[1]

# Coefficients of lambda^2 - (a + d)*lambda + (a*d - b*c) = 0.
eigenvalues = np.roots([1, -(a + d), a * d - b * c])

print(f"Characteristic equation: ({a} - lambda) * ({d} - lambda) - {b} * {c} = 0")
print()

for i, eigenvalue in enumerate(eigenvalues, start=1):
    # Add x = 1 so the eigenvector equations form a solvable system.
    system = np.array([[a - eigenvalue, b], [1, 0]])
    eigenvector = np.linalg.solve(system, [0, 1])

    print(f"Eigenvalue {i}: {np.real_if_close(eigenvalue)}")
    print(f"Eigenvector: {np.real_if_close(eigenvector)}\n")

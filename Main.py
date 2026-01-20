A = int(input("Enter value for A (0 or 1): "))
B = int(input("Enter value for B (0 or 1): "))
C = int(input("Enter value for C (0 or 1): "))

X1 = A & B        # AND gate
X2 =  ~( B | C )
X3 = B & C        # AND gate
X4 = X2 & X3      # AND gate
Q = X1 | X4       # OR gate

print("Output Q =", Q)

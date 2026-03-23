import niutono
import math

def f(x):
    return (x**2 - 3)**2/4-1

# Test Newton's method
result, iterations = niutono.niutono_metodo_fun(f, 5)
print(f"Newton result: x = {result}")
print(f"Type of result: {type(result)}")
print(f"f(x) = {f(result):.15f}")
print(f"Iterations: {iterations}")

# Compare to true sqrt(3)
true_min = math.sqrt(3)
print(f"\nTrue minimum point: x = sqrt(3) = {true_min}")
print(f"f(sqrt(3)) = {f(true_min):.15f}")
print(f"Difference: {abs(result - true_min):.2e}")

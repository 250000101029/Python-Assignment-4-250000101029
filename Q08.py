import math
a = int(input("a: "))
b = int(input("b: "))
print("GCD =", math.gcd(a, b))
print("LCM =", a * b // math.gcd(a, b))

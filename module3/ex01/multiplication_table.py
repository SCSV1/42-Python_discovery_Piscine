#!/usr/bin/env python3
#shebang 

print("Enter a Number");
numero = int(input());

i = 0;

while i <= 10:
    print(f"{numero} x {i} = {numero * i}");
    i += 1;

#!/usr/bin/env python3
#shebang 

print("Enter The First Number:");
first = int(input());

print("Enter The Second Number:");
second =int(input());

result = first * second;

print(result);

if result == 0:
    print("The result is positive and negative.");

if result < 0:
    print("The Result is Negative");

if result > 0:
    print("The Result is Positive");
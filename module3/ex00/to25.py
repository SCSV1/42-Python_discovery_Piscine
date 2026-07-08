#!/usr/bin/env python3
#shebang 


number = int(input("Enter a Number Less Than 25: "));

if number > 25:
    print("Error");

while number <= 25:
    print("Inside the loop, my variable is", number);
    number += 1;
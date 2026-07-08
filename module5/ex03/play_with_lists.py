#!/usr/bin/env python3
#shebang 


list = [2, 8, 9, 48, 8, 22, -12, 2];
print(list)

new_list = set([number + 2 for number in list if number > 5]);


print(new_list)
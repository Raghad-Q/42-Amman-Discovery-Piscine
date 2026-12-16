#!/usr/bin/env python3

number = int(input("Enter a number\n"))

counter = 0

while counter < 10:
    result = counter * number
    print(f"{counter} x {number} = {result}")
    counter += 1

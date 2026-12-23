#!/usr/bin/env python3

def average(class_dict):
    total = sum(class_dict.values())
    number_of_students = len(class_dict)
    return total / number_of_students


class_3B = {
    "marine": 18,
    "jean": 15,
    "alice": 8,
    "sophie": 9
}

class_3C = {
    "john": 17,
    "margot": 15,
    "jean": 8,
    "marie": 13
}

print(average(class_3B))
print(average(class_3C))

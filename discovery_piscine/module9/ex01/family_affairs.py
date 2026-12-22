#!/usr/bin/env python3

def find_the_redheads(hair):
    redheads = list(filter(lambda name: hair[name] == "red", hair))
    return redheads


hair = {
    "florian": "red",
    "marie": "blond",
    "virginie": "brunette",
    "david": "red",
    "franck": "red"
}

print(find_the_redheads(hair))

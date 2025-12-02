#!/usr/bin/env python

with open("inp1.txt", "r") as f:
   data = f.read().splitlines()

c =0

val = 50
for rot in data:
    direction, step = rot[:1], int(rot[1:])
    mult =1
    if direction == "L":
        mult = -1
    val = (100 + val + mult*(step%100))%100
    if val == 0:
        c+=1


    print(direction, step, val)

print("c", c)

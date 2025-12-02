
with open("inp2.txt", "r") as f:
   data = f.read().splitlines()

c =0

val = 50
for rot in data:
    direction, step = rot[:1], int(rot[1:])
    mult =1
    stepwise_incr, rest_incr, parval_incr = 0,0, 0
    if direction == "L":
        mult = -1
    #step# wise_incr = abs(step//100)
    # r = mult*step
    # parval = val+r
    # print()
    # print(mult*step)
    # print(val, r, parval)
    # parval_incr = abs(parval//100)
    # final = (100 + parval)%100
    # if parval != final:
    #     rest_incr = 1
    # if val == 0:
    #     c+=1

    newval = val + mult*step
    stepwise_incr = abs(newval//100)
    val = newval%100

    c += stepwise_incr + rest_incr + parval_incr
    print(direction, step, val, newval, stepwise_incr)

print("c", c)

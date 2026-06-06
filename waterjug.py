def water_jug(jug1_c,jug2_c, target):
    jug1 = 0
    jug2 = 0
    while (jug1 != target and jug2 != target):
        if jug1 == 0:
            jug1 = jug1_c
            print(f"Fill Jug 1: ({jug1}, {jug2})")
        #pour jug1 into jug2
        transfer = min(jug1, jug2_c - jug2)
        jug1 -= transfer
        jug2 += transfer
        print(f"Transfer from Jug 1 to Jug 2: ({jug1}, {jug2})")
        if jug2==target or jug1==target:
            break
        if jug2 == jug2_c:
            jug2 = 0   
            print(f"Empty Jug 2: ({jug1}, {jug2})")


# Example usage
jug1_capacity = 8
jug2_capacity = 3
target_amount =7
water_jug(jug1_capacity, jug2_capacity, target_amount)
print("Target achieved!")
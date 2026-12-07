def slope(p1, p2):
    dx = p2[0] - p1[0]
    dy = p2[1] - p1[1]
    if dx == 0:
        return none  
        return dy / dx

print(slope((1, 2), (3, 4)))    
print(slope((1, 2), (1, 2)))   
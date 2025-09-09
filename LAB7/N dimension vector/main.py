from vector import Vector
v1 = Vector(3)
v2 = Vector(3)
v1[0], v1[1], v1[2] = 2, -1, 5
v2[0], v2[1], v2[2] = 7, 4, 6

print("v1 + v2 =", v1 + v2)
print("v1 - v2 =", v1 - v2)
print("Dot product =", v1.dot(v2))
print("Cross product =", v1.cross(v2))
v3 = v1.clone()
print("Cloned v1 =", v3)

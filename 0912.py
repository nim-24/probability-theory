print("задание 1")

p1 = 0.6
p2 = 0.7
p3 = 0.8
p4= 0.9
print(f"вероятность, что не более чем в трех ящиках Р={(1-(p1*p2*p3*p4))}")
p0 = (1-p1) * (1-p2) * (1-p3) * (1-p4)
p_one = (p1 * (1-p2) * (1-p3) * (1-p4)+ (1-p1) * p2 * (1-p3)
    * (1-p4)+ (1-p1) * (1-p2) * p3 * (1-p4)+ (1-p1) * (1-p2) * (1-p3) * p4)
print(f"не менее чем в двух ящиках {1-p0-p_one}")

print("задание 2")

vse_ishodi = 6*6*6
a = 1 / vse_ishodi
b = 6/vse_ishodi
print("a): ", a)
print("b): ", b)

print("задание 3")

p11 = (3*5)/vse_ishodi
p12 = (6*3*5)/vse_ishodi
p13 = (6*5*4)/vse_ishodi
print("a): ", p11)
print("б): ", p12)
print("в): ", p13)

print("задание 4")

p_popadaniya = 0.8
limit = 0.4
shots = 0
while p_popadaniya ** shots > limit:
    shots += 1
print(shots)  

print("задание 5")

import math
p_inside_circle = math.pi / (3 * math.sqrt(3))
p_a = 1.0
p_small_segment = (1 - p_inside_circle) / 3
p_b = 4 * p_inside_circle * p_small_segment**3
print("а)", p_a)
print("б)", p_b)

print("задание 6")

from math import comb 
p = comb(6, 4) / comb(10, 4)
print(p)  # 1/14 ≈ 0.0714

print("задание 7")

p_sequence = (1 / 5) * (1 / 4) * (1 / 3)
p_any_order = 6 * p_sequence
print("а)", p_sequence)   
print("б)", p_any_order)  

print("задание 8")

from math import comb
total = comb(25, 3)
p_three_known = comb(20, 3) / total
p_at_least_three_known = p_three_known
print(p_three_known) 
print("задание 9")
from itertools import product
faces = range(1, 11)
favorable = 0
total = 0
for rolls in product(faces, repeat=3):
    total += 1
    if rolls == (1, 2, 3):
        favorable += 1
print(favorable / total) 

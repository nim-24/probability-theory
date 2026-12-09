p1 = 0.6
p2 = 0.7
p3 = 0.8
p4= 0.9
print("задание 1")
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

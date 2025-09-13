son = 1
while son <= 100:
    print(son)
    if son == 50:
        break   
    son += 1
#2
a=1
while a>0:
    a=int(input("Musbat son kiriting: "))
    if a<0:
        break
#3
for i in range(3, 21):
    if i % 2 == 0:
        continue
    print(i)
#4
a = 0
while True:
    a = int(input("Juft son kiriting: "))
    if a % 2 != 0:
        continue
#5
a = 0
while True: 
    a = input("harhil son kiriting: ")
    if a == "stop":
        break
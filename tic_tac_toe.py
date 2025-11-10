import random 

def show(b):
    print(f"\n{b[0]}|{b[1]}{b[2]}\n|{b[3]}{b[4]}|{b[5]}\n{b[6]}|{b[7]}{b[8]}\n")

def win(b,a):
    for x,y,z in [(0,1,2),(3,4,5),(6,7,8),(0,3,6),(1,4,7),(2,5,8,),(0,4,8),(2,4,6)]:
        if b[x]==b[y]==b[z]==s: return True

def move(b,s):
    while True:
        m=int(input("Move(1-9):"))-1
        if 0<=m<9 and b[m].isdigit(): b[m]=s; break
        print("Invalid")

def a(b,a,p):
    for i in range(9):
        if b[i].isdigit():
            for sym in [a,p]:
                c=b.copy(); c[i]=sym
                if win(c,sym): b[i]=a; return
    b[random.choice([i for i in range(9)if b[i].isdigit()])]=a

def game():
    b=[str(i)for i in range(1,10)]
    ps,ai_s=('X','0') if input("Be X or 0? ").upper()=='X'else ('0','X') 
    t='P'

    while True:

          show(b)

          move(b,ps) if t=='P' else ai(b,ai_s,ps)

          if win(b,ps if t=='P' else ai_s): show(b); print(t,"wins!"); break

          if all(not i.isdigit() for i in b): show(b); print("Tie!"); break

          t='A' if t=='P' else 'P'
game()
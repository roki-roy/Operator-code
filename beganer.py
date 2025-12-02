#type of operator-
#...Hear are example of four types of operator--
"1.Arithmetic operator"
"2.Relational/comparision operator"
"3.Assignment operator"
"4.Logic operator"

"...Arithmetic operator:-"
#additional:

a = 20
b = 30
sum = a + b
print("the ans:", sum) #the ans:50

#subtraction:

x = 58
y = 30
sum = x - y
print("the ans:", sum) #the ans:28

#..Multiplication:

x = 22
y = 12
sum = x*y
print("the ans:", sum) #the ans:264

#..Division:

x = 12
y = 12
sum = 12/12
print("the ans:", sum) #the ans: 1.0


"..Relational operator:-"

#..Equal to(==)

a = 20
b = 20
print("the configer:", a == b) #the configer: True

a = 20
b= 10
print("the configer:", a == b) #the configer: False

#..not equal to(!=)

x = 10
y = 6
print("the configer:", x != y) #the configer:True

x = 10
y = 10
print("the configer:", x != y) #the configer:False

#..Greater then(>)

a = 50
b = 20
print("the configer:", a > b) #the configer:True
print("the configer:", a < b) #the configer:False

#..Greter then or equal to(>=)

x = 60
y = 50
print("the configer:", x >= y) #the configer:True
print("the configer:", x <= y) #the configer:False

#..Less then(<)

a = 90
b = 75
print("the equation:", a < b) #the equation:False
print("the equation:", a > b) #the equation:True

#..Less then or equal to(<=)

x = 90
y = 89
print("the equation:", x <= y) #the equation:false
print("the equation:", x >= y) #the equation:True


"Assignment operator:-"
#..Add to Assignment(+=)

a = 6
a += 4 
print(a) # a = a + 4 = 10

#..Subtract and assign(-=)
x = 15
x -= 5
print(x) #x = x - 5 = 10    

#..Multiply and Assign(*=)

a = 50
a *= 2
print(a) #a = a*2 = 100

#..Divider and assign(/=)

x = 100
x /= 50
print(x) #x = x/50 = 2.0

#..Modular assign(%=)

a = 20
a %= 3
print(a) # a = a%3 = 2

#..Floor operator(//=)

x = 13
x //= 2
print(x) # x = x//2 = 6

"logical operator:-"
#.. NOT ope:

x = True
print("the equn:", not x) #the equn:False

x = False
print("the equn:", not x) #the equn:True

#..AND ope:

a = 50
b = 60
print(a < b and b > a) #True
print(a > b and a < b) #False

#..OR ope:

x = 90
y = 100
print(x < y or y > x) #True
print(x > y or y < x) #False

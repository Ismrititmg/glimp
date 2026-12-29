#while loop is kind where it keeps on looping until the statement is false
print('BANK OF CODÉDEX')

pin = int(input('Enter your PIN: '))

while pin != 1234:
  pin = int(input('Incorrect PIN. Enter your PIN again: '))

if pin == 1234:
  print('PIN accepted!')

tries = 0

while tries != 6:
  tries = int(input("tries number:  "))

print("You got it!")

tries = 0

while tries <3 and tries !=6:
  tries = int(input("tries number:  "))

print("You got it!")

# Write code below 💖

guess = 0
tries = 0

while tries<10 and guess!=6:
  tries = tries+1
  guess = int(input("Guess number:  "))

if guess==6:
  print("congratulation")
else:
  print("try again")

#The range() function returns a sequence of numbers. By default, the sequence starts at 0 and increments by 1, ending at a specified number.

for i in range(6):
  print(i)

#start n stop
for i in range(2, 6):
  print(i)

#Add a "step", and we can skip numbers:

for i in range(0, 20, 5):
  print(i)

#The "step" can even be negative, which makes range() count backwards! 🚀

for i in range(5, 0, -1):
  print(i)

print('Liftoff!') #Notice how this stops at 1, not 0. The "stop" number is never included, even when counting backwards.


for i in range(1,101):
 i="I will not use Snapchat in class"
 print(i)

for j in range(1,101):
 j="Art of not letting single negativity touch shit out of you!!"
 print(j)

#String concatenation is the process of joining text strings together using the + operator.
for i in range(5):
  print('The square of ' + str(i) + ' is ' + str(i*i))  #str(): converts it into a text representation

#------------String interpolation: simpler way to insert values into strings------#
# f-string, which lets us insert values directly inside { } curly braces:

for i in range(5):
  print(f'The square of {i} is {i*i}')

for i in range(99,0,-1):
 print(f'{i} bottles of beer on the wall')
 print(f'{i} bottles of beer')
 print('Take one down, pass it around')
 print(f'{i-1} bottles of beer on the wall')


#program that outputs numbers from 1 to 100.

#For multiples of 3, print "Fizz" instead of the number.
#For multiples of 5, print "Buzz" instead of the number.
#For multiples of 3 and 5, print "FizzBuzz".
for num in range(1, 101):
  if num % 3 == 0 and num % 5 == 0:
    print('FizzBuzz')
  elif num % 3 == 0:
    print('Fizz')
  elif num % 5 == 0:
    print('Buzz')
  else:
    print(num)
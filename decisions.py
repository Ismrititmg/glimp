import random
num = random.randint(0,1) #rolls a num that's 0 or 1
if num>0.5:
  print('Heads') 
else: #format errors
    print('Tails')

#if condition:
  # code inside
 
grade = 61
if grade >= 60:
  print('You passed.')
else:
  print('You failed.')

#Relational Operators: comparing two values, == equal to, != not equal to, > , <, >=, <=
ph = int(input('between 0-14: '))
if ph>7:
  print('Basic')
elif ph<7:       #elif = else if, used betn if and else
  print('Acidic')
else:
  print ('Neutral')

# let's import random module so we can use its functions, randint is random integer calling from given range
import random
num = random.randint(0,9)
print (num)


#- Alternative approach: random.choice() + a list.
import random
question=input('Question:')
num=random.randint(1,9)
if num==1:
  answer='Yes - definitely.'
elif num==2:
  answer='It is decidedly so.'
elif num==3:
  answer='Without a doubt.'
elif num==4:
  answer='Reply hazy, try again.'
elif num==5:
  answer='Ask again later.'
elif num==6:
  answer='Better not tell you now.'
elif num==7:
  answer='My sources say no.'
elif num==8:
  answer='Outlook not so good.'
else:
 answer='Very doubtful.'
print("Question:" + question)
print("Magic 8 Ball: " + answer)



# Logical operators, also known as Boolean operators, combine and evaluate two conditions. They are and, or, and not operators.

height= int(input('Height:'))
credit= int(input('Credit:'))
if height>=137 and credit>=10:
  print("Enjoy the ride!")
elif credit>=10 and height<137:
  print("You are not tall enough to ride.")
elif height>=137 and credit<10:
  print("You don't have enough credit.")
else:
  print("You don't have enough height and credit")
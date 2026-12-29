#Write a program that asks the user some questions with the int() and input() functions:

#Q1) Do you like Dawn or Dusk?
#   1) Dawn
#   2) Dusk

#If answer is equal to 1, Gryffindor and Ravenclaw both get a +1.
#Else if answer is equal to 2, Hufflepuff and Slytherin both get a +1.
#Else, output the message "Wrong input."

Gryffindor=0
Ravenclaw=0
Hufflepuff=0
Slytherin=0
print("Q1) Do you like Dawn or Dusk?\n1) Dawn\n2)Dusk")
answer = int(input('Enter your answer (1-2):'))
if answer==1:
  Gryffindor +=1
  Ravenclaw +=1
elif answer==2:
  Hufflepuff +=1
  Slytherin +=1
else:
  print('"Wrong input"')

print("Q2) When I’m dead, I want people to remember me as:\n1) The Good\n2) The Great\n3) The Wise\n4) The Bold")
answer = int(input('Enter your answer (1-4):'))
if answer==1:
  Hufflepuff +=2
elif answer==2:
  Slytherin +=2
elif answer==3:
  Ravenclaw +=2
elif answer==4:
  Gryffindor +=2
else:
  print('"Wrong input"')
print("Q3) Which kind of instrument most pleases your ear?\n1) The violin\n2) The trumpet\n3) The piano\n4) The drum")
answer = int(input('Enter your answer (1-4):'))
if answer==1:
  Slytherin +=4
elif answer==2:
  Hufflepuff +=4
elif answer==3:
  Ravenclaw +=4
elif answer==4:
  Gryffindor +=4
else:
  print('"Wrong input"')

print(Gryffindor)
print(Ravenclaw)
print(Hufflepuff)
print(Slytherin)
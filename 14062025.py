#14/06/2025
#
#Repeating Code
#
#def - one of the most important function in Python. 
#def stands for define
#I am going to use it to create a function
#A function can take parameters (inputs)
#It can return a value using return
#The code inside the function must be indented

#SCHEMA:
#def function_name(parameters):
    # code block (indented)
    #return result(calling function)

#EXAMPLE:

def greet():
    print('Greetings, Anton')
    print('I hope you are having a wonderful day!')
greet()
greet()
greet()


#
#Getting Inputs
#
def greet(name):
    print('Greetings, ' + name)
    print('I hope you are having a wonderful day!')
    
greet('Anton')
greet('Tim')
greet('Bob')


#
#Returning Values
#
def greet(name):
    return'Greetings, ' + name
      
greet('Anton')

#`return gives the result back** to the code that called the function — so I can use it later (store it, compare it, etc.)
#`print only shows the result on screen**, but I can’t use it in calculations or logic
#If I used print(a + b) inside the function, it would just display 5, but I couldn’t store or reuse it.
#return = give back the value
#print = just show it

#More on Identtion
#
#Identation is particulary important when defining function.
#
def greet():
    name = "Anna"
    school = "Masterschool"
    print(f'Hey, {name}!')
    print(f'Welcome to {school}!')
    
#Python formaly indorses the use of 4 spaces per indentation level. Or use a Tab instead of 4 spaces.
#Consistensy is a key.
#
def correct_function():pass
print("This works fine.")
#
#If you ever find yourself in a situation where a code block is required (like after a colon), 
#but you don't know which code to write yet, you can use the pass statement. 
#It acts as a placeholder and allows the program to run smoothly without any interruption. 
#Try adding a pass in the above example(after colon), and observe the difference!

# Indent It!
#
def my_function():
    x = 10
    y = 5
    sum = x + y
    print(sum)
#
#This is the end of the function definition
#my_function() 
#We're calling the function

def(greet):
    name = 'Anna'
    school = 'Masterschool'
    print(f'Hey, {name}!')
    print(f'Welcome to {school}!')
greet('name')
greet('school')


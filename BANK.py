from time import sleep

def da_thing():
    sleep(1)
    print ("...")
    sleep(1)

def getint(question):
    while True:
        try:
            a = int(input(question))
            da_thing
            return a
        except ValueError as e:
            print (f"{e}\nError! Please enter a whole number.")
            da_thing

name = input("What\'s is your name? ")
da_thing
amount = getint(f"Hey {name}, how much do you want to withdraw? ")
notesof100 = amount//100
notesof50 = (amount%100)//50
notesof10 = (amount%100%50)//10
remainder = (amount%100%50%10)
da_thing
print (f"The amount of hundreds notes needed is {notesof100}")
da_thing
print (f"The amount of fifties notes needed is {notesof50}")
da_thing
print (f"The remainder is {remainder}")
from time import sleep

def da_thing():
    sleep(1)
    print ("...")
    sleep(1)

def getint(question):
    while True:
        try:
            a = int(input(question))
            return a
            da_thing
        except ValueError as e:
            print (f"{e}\nPlease enter a whole number:")
            da_thing
            

name = input("I\'m help you calculate your average score but first, what\'s your name? ")
da_thing
subject1 = getint(f"Hey {name}, how much did you score in your first subject? ")
da_thing
subject2 = getint(f"Hey {name}, how much did you score in your second subject? ")
da_thing
subject3 = getint(f"Hey {name}, how much did you score in your third subject? ")
da_thing
subject4 = getint(f"Hey {name}, how much did you score in your fourth subject? ")
da_thing
subject5 = getint(f"Hey {name}, how much did you score in your fifth subject? ")
da_thing
combined = (subject1 + subject2 + subject3 + subject4 + subject5)
average = combined/5
print (f"Your average was {average}.")
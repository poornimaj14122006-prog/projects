def chatbot():
    while True:
     question=input("ask something").lower().strip()
     if  question=="hello":
        print("hi,varshu!")
     elif question =="how are you":
        print("i am fine")
     elif question=="what is your name?":
        print(" i am your chatbot")
     elif question=="bye":
        print("Goodbye,have a nice day")
        break
     else:
        print("i am still learning")

chatbot()
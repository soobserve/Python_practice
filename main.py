feelings=[]
print("Hello!")
Joy=input("What is your name?")
print(f"Nice to meet you {Joy}")
mood=input(f"{Joy}, How are you feeling today?")
feelings.append(mood)
if mood=="good":
    print("That's great!")
    print("I'm happy for you!")
elif mood=="tired":
    print("I'm sorry to hear that")
    print("You should get some rest")
elif mood=="happy":
    print("That's amazing!")
    print("Hope you feel that way for a long time")
elif mood=="sad":
    print("I'm sorry. Are you okay?")
    record=input("Do you want to record your feelings? (Yes or No)")
    if record=="yes":
        note=input("Okay, whenever you're ready:")
        feelings.append(note)
        print("Okay, I've recorded that.")
        print("I hope you feel better soon.")
    elif record=="no":
        print("Okay, I'm here if you need to talk.")
else:
    print("Thanks for sharing")
print("\nHere is what you recorded:")
for f in feelings:
    print("-",f)
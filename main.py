# Basic Chatbot
print("I am AI Bot !! What's your name ? ")
name=input()

print(f"Nice to meet you , {name} !")

mood=input("How are you feeling today ? (good/bad):").lower()

if mood=="good" :
    print("I am glad to hear that !!")
    
elif mood=="bad" :
    print("I am sorry to hear that ! Hope things get better soon .")
    
else :
    print ("Invalid Choice")

goal=input("What's your goal today ? (nothing/playing/singing):").lower()
print("Nice.Thank you for contacting Ai Bot !! Have a nice Day !!")

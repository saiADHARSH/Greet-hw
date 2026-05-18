print("Hello! I am AI bot! What is your name?")
name = input()
print(f"Nice to meet you, {name}!")

print("How are you today? (good/bad)")
mood = input().lower()

if mood == "good":
    print("Glad to hear that!")
elif mood == "bad":
    print("Im sorry to hear that. Hope things get better soon!")
else:
    print("I see. I know it's hard to put feeling into words.")

print("What is your favorite hobby?")
hobby = input()
print(f"Wow, {hobby} sounds like a lot of fun!")

# New Feature 1: Favorite Food
print("What is your favorite food?")
food = input()
print(f"Yum! {food} is delicious!")

# New Feature 2: Favorite Animal
print("What is your favorite animal?")
animal = input()
print(f"Awesome! {animal}s are amazing creatures!")

print(f"Well, See you later, {name}! Goodbye!")

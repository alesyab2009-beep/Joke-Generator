import random
#list
jokes = [
  {
    "question" : "Why did the chicken cross the road",
    "answer" : "idk"
  },
  {
    "question" : "why did the computer go to the doctor",
    "answer" : "it had a virus"
  }
]
#generate
def generate_joke() :
  joke = random.choice(jokes)
  print ("Random Joke")
  print (joke["question"])
  print (joke["answer"])
#run it
print ("welcome")

while True:
    input("\nPress Enter to generate a joke...")

    generate_joke()

    choice = input("\nWant another joke? (yes/no): ").lower()

    if choice != "yes":
        print("Thanks for using me")
      break

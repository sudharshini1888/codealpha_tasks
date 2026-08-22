import random
words=["apple","mango","orange","banana","kiwi"]
word=random.choice(words)
guessed=[]
wrong_guesses=0
max_attempts=6
print("WELCOME TO HANGMAN")
print("Guess the word one letter at a time")
print("You can take maximum of six guesses")
print("HINT:The word is a fruit")
while wrong_guesses<max_attempts:
    display_word="_"
    for letter in word:
        if letter in guessed:
            display_word+=letter+"_"
        else:
            display_word+="_"
    print("\nWord:",display_word)
    print("Wrong guesses:",wrong_guesses,"/",max_attempts)
    if all(letter in guessed for letter in word):
        print("Congratulations!You have guessed the word")
        print("The word was:",word)
        break
    guess=input("Enter a letter:").lower()
    if len(guess)!=1 or not guess.isalpha():
        print("Please enter a valid letter")
        continue
    if guess in guessed:
        print("You already entered that letter")
        continue
    guessed.append(guess)
    if guess in word:
        print("correct guess!")
    else:
        wrong_guesses+=1
        print("Wrong guess!")
if wrong_guesses==max_attempts:
   print("\nGame Over!")
   print("The correct word was: ",word)


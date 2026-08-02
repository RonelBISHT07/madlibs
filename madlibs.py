from ast import FloorDiv
from random import randint
import copy

print("Welcome to Mad Libs! Please provide the following words:")

playing=input("Lets play shall we?\n")


if playing.lower() == "yes":
    print("Great! Let's get started.")

    noun1 = input("Enter a noun: ")
    noun2 = input("Enter another noun: ")
    adjective1 = input("Enter an adjective: ")
    adjective2 = input("Enter another adjective: ")
    verb1 = input("Enter a verb: ")
    place1 = input("Enter a place: ")
    adverb1 = input("Enter an adverb: ")
    adverb2 = input("Enter another adverb: ")
    exclamation1 = input("Enter an exclamation: ")


    #printing the madlib story
    print("\nHere's your Mad Libs story:\n")
    print(f"Once upon a time in {place1}, there was a {adjective1} {noun1} who loved to {verb1} {adverb1}. One day, it met a {adjective2} {noun2} who was very {adverb2}. They both exclaimed, '{exclamation1}!' and became the best of friends.")

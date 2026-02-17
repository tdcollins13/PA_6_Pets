"""
File Name: PA_6_Pets
Author: Tyler D. Collins
Date: 2/17/2026

Purpose: This program utilizes a for loop to unpack the contents of a list. The 
list contains 4 dictionaries comprised of key-value pairs that describe a type 
of pet and the name of its owner. As the list is unpacked, the dictionary 
contents are output to the terminal.
"""

# Create four dictionaries for pets and their owners, add them to a list
pet_1: dict[str, str] = {
    'animal': "dog",
    'owner': "Tim"
}
pet_2: dict[str, str] = {
    'animal': "cat",
    'owner': "Tina"
}
pet_3: dict[str, str] = {
    'animal': "snake",
    'owner': "Trevor"
}
pet_4: dict[str, str] = {
    'animal': "parakeet",
    'owner': "Tatum"
}

pets: list = [pet_1, pet_2, pet_3, pet_4]

# Unpack contents of dictionaries within 'pets' list using for loop
pet_num = 0
for pet in pets:
    pet_num += 1
    print(f"Pet {pet_num} is a {pet['animal'].title()} owned by {pet['owner']}")
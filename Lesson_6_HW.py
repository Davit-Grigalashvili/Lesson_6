####################################################
# Task 1
####################################################

# scores = []
# scores.append(45)
# scores.append(88)
# scores.append(92)
# scores.append(60)
# scores.append(75)


# scores.remove(45)  

# average = sum(scores) / len(scores)


# print("Average:", average)
# print("Highest:", max(scores))
# print("Lowest:", min(scores))

# scores.sort() 
# print("Sorted scores:", scores)


# passed_scores = [score for score in scores if score >= 60]
# print("Passed scores:", passed_scores)

#################################################
# Task 2
#################################################


# inventory = ["apple", "banana", "orange", "apple", "kiwi", "apple"]
# new_items = ["mango", "grape"]

# print("Apple count:", inventory.count("apple"))
# print("First orange index:", inventory.index("orange"))

# inventory.extend(new_items)  
# print("Updated inventory:", inventory)
# print("Backword inventory:", inventory[::-1])



####################################################
# Task 3
####################################################



locations = [
    ("Tbilisi", 41.71, 44.82),
    ("Batumi", 41.64, 41.63),
    ("Kutaisi", 42.26, 42.71),
]


for city, latitude, longitude in locations:
    print(f"City: {city}, Latitude: {latitude}, Longitude: {longitude}")



city_names = [city for city, latitude, longitude in locations]

print("City names:", city_names)
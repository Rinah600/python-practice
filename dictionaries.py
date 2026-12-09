# used to store data in key:value pairs
thisdict = {
  "brand": "Ford",
  "model": "Mustang",
  "year": 1964,
  "colors": ["red", "white", "blue"]
}
print(thisdict)
print(thisdict["brand"]) #to print the brand value of the dictionary
print(len(thisdict)) #returns the dictionary length
print(type(thisdict))

thisdict = dict(name = "John", age = 36, country = "Norway") #creates a dictionary
print(thisdict.keys()) #keys() outpts a list of all keys


car = {
"brand": "Ford",
"model": "Mustang",
"year": 1964
}

print(car) #before the change
car["color"] = "white"

print(car.items()) #items() returns each item as a tuple in a list
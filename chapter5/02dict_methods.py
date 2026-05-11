marks={
  "Harry":100,
  "Aanand":54,
  "Ramesh":89,
   0 :"Harry"
}
#print(marks.items())   #prints all the items
#print(marks.keys()) 
#print(marks.values()) 
#marks.update({"Harry":99, "Renuka":100})

print(marks.get("Harry2")) #if the item is not in the data dictionary and there is used .get then it prints None
print(marks["Harry2"])  #if the item is not in the data dictionary and there is used [ ] then it returns an  Error
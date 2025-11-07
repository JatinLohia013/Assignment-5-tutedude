dict={"Anuj":78,"Jatin":100,"Ritu":20,"Kirti":57,"Bhumika":46,"Atul":98}
name=input("Enter the name to find: ")
for key in dict:
    if (key==name):
        print(f"{name}'s marks is: {dict[key]}")
        break
else:
    print("Student not found")    
        
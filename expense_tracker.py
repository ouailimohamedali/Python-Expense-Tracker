def add_expense():
description = input("Description : ")
amount = float(input("Montant : "))
expenses.append({
"description": description,
"amount": amount
})
print("Depense ajoutee !")
n = 5
countries = [
    ["Kosovo", "Pristina"],
    ["Kenya", "Nairobi"],
    ["Pakistan", "Islamabad"],
    ["India", "Delhi"],
    ["Srilanka", "Colombo"]
]

find = "Kenya"
result = ""
for i in range(len(countries)):
    if countries[i][0] == find:
        result+=countries[i][1]
if result != "":
    print(result)
else:
    print("NONE")

#Solved on 11 August 2025
'''countries = {
    "Kosovo": "Pristina",
    "Kenya": "Nairobi",
    "Pakistan": "Islamabad",
    "India": "Delhi",
    "Srilanka": "Colombo"
}

find = "Kenya"
result = countries.get(find, "NONE")
print(result)'''




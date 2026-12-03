# Get the abbreviation as input
# Give the Acronym as the output

s = "Automated teller machine"
l = s.split()
result = ""
for i in range(len(l)):
        a = l[i][0]
        result+=a
print(result.upper())
# Solved on 10 August 2025



#This is my case such that If there is a lower case in the input then don't consider it
'''s = "Federal Bureau of Investigation"
l = s.split()
result = ""
for i in range(len(l)):
    a = l[i][0]
    if a.isupper():
        result += a
    else:
        continue
print(result)'''

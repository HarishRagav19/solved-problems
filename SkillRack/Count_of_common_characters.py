'''a = "India"
b = "China"  #So o/p-> 3 [Because I,a,n are common in both the words]
r = set(a) & set(b)
print(len(r))'''   #Simple and useful but We must also count exact Duplicates

'''a = "abcdabcda"
b = "dcbadcbaz"
l = []
for i in a:
    if i in b:
        l.append(i)
print(len(l))'''    #This too works but not for exact duplicates

a = "abcdabcda"
b = "dcbadcbaz"
mutable_b = list(b)
count = 0
for i in a:
    if i in mutable_b:
        count += 1
        mutable_b.remove(i)
print(count)       #Works for every testcase

#Code 2 Error:
   # a b c d a b c d a
   # d c b a d c b a z

   # The code 2 gives output as 9 beacuse it takes in all 3 'a' from the string a
   # But actually there is no exact match for a in b so it gives error.
   # Whereas in code 3 we removed the matched group so the a in string-a is left out separately it does not count.
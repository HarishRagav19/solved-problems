# Line one input : M and N
# Line Two input:  A List of M values
# Output : Print Max sum of N values

# Statement : Given N positive integers, find the maximum sum S that can be obtained by adding exactly M out of the N integers.
#             The program must print the value of the maximum sum S.

#Code:
m,n = 5,2
l = [9,2,1,5,40]
l.sort(reverse=True)
result = l[:n]
print(l)
print(sum(result))

#Solved July 22 2025
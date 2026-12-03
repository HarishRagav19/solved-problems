m,n = 18,12
a,b = 6,3
l = [14.3,15.2,10.5,12.5,15.2,14.3,10.25,10.25,10.0]
interior= l[:a]
exterior= l[a:]
interior_value = sum(interior)*m
exterior_value = sum(exterior)*n
print(format(interior_value+exterior_value,".2f"))

l = [5107, 1234, 2948]
thousand = str((l[0]//1000))+str((l[1]//1000))+str((l[2]//1000))
hundred = str((l[0]//100)%10)+str((l[1]//100)%10)+str((l[2]//100)%10)
ones = str((l[0]//10)%10)+str((l[1]//10)%10)+str((l[2]//10)%10)
unit =str((l[0]%10))+str((l[1]%10))+str((l[2]%10))
result = int(min(thousand)+max(hundred)+min(ones)+max(unit))
print(result)



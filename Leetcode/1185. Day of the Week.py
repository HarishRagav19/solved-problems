## Steps:
## Given -> 31st of August 2019
## 1. Take the last 2 digits of the year and subtract 1 from it [19-1=18]
## 2. Take the answer from the above step and divide it by 4 and take answer [18/4=4]
## 3. Take all the days before the given day and add it. [31+29+31+30+31+30+31+31=243]
## 4. Sum up all the 3 values from the above 3 steps [243+18+4=265]
## 5. Divide the answer by 7 and take the remainder [265%7=6]
## 6. Take the century map like = 2000's -> sun, 1900's -> mon, 1800 -> wed, 1700's -> Fri
## 7. Here the year is 2000's so add 6 days from sun, monday starting from 1 so the result is saturday.

#input
# day = 6
# month = 3
# year = 1995
#
# #days in the week
# days_list = ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"]
#
# #Century Map
# century_map = {20:"Sunday", 19:"Monday", 18:"Wednesday", 17:"Friday"}
#
# #no of days in the month
# no_of_days_in_month = [31,28,31,30,31,30,31,31,30,31,30,31]
#
# #century finding
# century = int(str(year)[:2])
# print("The Century is->",century)
#
# #step 1
# step_1 = (year%100)-1
# print("The result value of step 1 is->",step_1)
#
# #step_2
# step_2 = int(format(step_1/4,".0f"))
# print("The result value of step 2 is->",step_2)
#
# #step_3
# step_3 = day
# for i in range(0,month-1):
#     step_3= step_3 + no_of_days_in_month[i]
# print("The result value of step 3 is->",step_3)
#
# #Step_4
# step_4 = step_1+step_2+step_3
# print("The result value of step 4 is->",step_4)
#
# #step_5
# step_5 = step_4%7
# print("The result value of step 5 is->",step_5)
#
# #Day of the century
# century_day = century_map.get(century)
# print("The Century day is->",century_day)
#
# #Index of century day in day list
# index_of_century_day_in_day_list = days_list.index(century_day)
# print("The index of century day in day list is->",index_of_century_day_in_day_list)
#
# #finding the day
# final_day = (index_of_century_day_in_day_list + step_5) % 7
# print("The day of the given input is->",days_list[final_day]) # Failed at 7th testcase

#-------------------------------------------------------------------------------------------------------------------------------

#input
day = 6
month = 3
year = 1995

# #days in the week
# days_list = ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"]
#
# #Century Map
# century_map = {20:"Sunday", 19:"Monday", 18:"Wednesday", 17:"Friday"}
#
# #no of days in the month
# no_of_days_in_month = [31,28,31,30,31,30,31,31,30,31,30,31]
#
# #century finding
# century = int(str(year)[:2])
# print("The Century is->",century)
#
# #step 1
# step_1 = (year%100)-1
# print("The result value of step 1 is->",step_1)
#
# #step 2 - Corrected using floor division
# step_2 = step_1 // 4
# print("The result value of step 2 is->",step_2)
#
# #step 3 - Added leap year handling
# step_3 = day
# for i in range(0,month-1):
#     if i == 1 and (year % 400 == 0 or (year % 4 == 0 and year % 100 != 0)):
#         step_3 += 29
#     else:
#         step_3 += no_of_days_in_month[i]
#
# print("The result value of step 3 is->",step_3)
#
# #Step 4
# step_4 = step_1+step_2+step_3
# print("The result value of step 4 is->",step_4)
#
# #step 5
# step_5 = step_4%7
# print("The result value of step 5 is->",step_5)
#
# #Day of the century
# century_day = century_map.get(century)
# print("The Century day is->",century_day)
#
# #Index of century day in day list
# index_of_century_day_in_day_list = days_list.index(century_day)
# print("The index of century day in day list is->",index_of_century_day_in_day_list)
#
# #finding the day
# final_day = (index_of_century_day_in_day_list + step_5) % 7
# print("The day of the given input is->",days_list[final_day]) # Error the input year is 2100😒
#----------------------------------------------------------------------------------------------------------------------------------

#input
day = 6
month = 3
year = 2100

#days in the week
days_list = ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"]

#Century Map
century_map = {
    21: "Saturday",
    20: "Sunday",
    19: "Monday",
    18: "Wednesday",
    17: "Friday"
}

#no of days in the month
no_of_days_in_month = [31,28,31,30,31,30,31,31,30,31,30,31]

#century finding
century = int(str(year)[:2])
print("The Century is->",century)

#step 1
step_1 = (year%100)-1
print("The result value of step 1 is->",step_1)

#step 2
step_2 = step_1 // 4
print("The result value of step 2 is->",step_2)

#step 3 - Leap year handling
step_3 = day
for i in range(0,month-1):
    if i == 1 and (year % 400 == 0 or (year % 4 == 0 and year % 100 != 0)):
        step_3 += 29
    else:
        step_3 += no_of_days_in_month[i]

print("The result value of step 3 is->",step_3)

#Step 4
step_4 = step_1 + step_2 + step_3
print("The result value of step 4 is->",step_4)

#step 5
step_5 = step_4 % 7
print("The result value of step 5 is->",step_5)

#Day of the century
century_day = century_map.get(century)
print("The Century day is->",century_day)

#Index of century day in day list
index_of_century_day_in_day_list = days_list.index(century_day)
print("The index of century day in day list is->",index_of_century_day_in_day_list)

#finding the day
final_day = (index_of_century_day_in_day_list + step_5) % 7
print("The day of the given input is->",days_list[final_day])



'''import math
first_rupee = 30
second_rupee = 35
first_hour = 5
Total_kilometers = 500

travelling_time = math.ceil(Total_kilometers / 60)
remaining_hour = travelling_time - first_hour
first_cost = first_rupee * first_hour
second_cost = second_rupee * remaining_hour
total_sum = first_cost + second_cost

print(travelling_time)
print(remaining_hour)
print(first_cost)
print(second_cost)
print(total_sum)''' # My code got out in one condition


first_rupee = 30
second_rupee = 35
first_hour = 10
Total_kilometers = 5
travelling_time = (Total_kilometers + 59) // 60  # Round up to nearest hour without using math

if travelling_time <= first_hour:
    total_sum = first_rupee * travelling_time
else:
    remaining_hour = travelling_time - first_hour
    first_cost = first_rupee * first_hour
    second_cost = second_rupee * remaining_hour
    total_sum = first_cost + second_cost

print(total_sum)
# resolved code after working out in note and asked copilot what to use instead math
'''There are N laps in a car race.
For each lap, the program must accept the lap time(in seconds) in 8-bit binary format as the input.
The program must find the total race time and print it in the format of HH:MM:SS as the output.

Boundary Condition(s):
2 <= N <= 100

Input Format:
The first line contains N.
The next N lines, each contains the lap time(in seconds) in 8-bit binary format.

Output Format:
The first line contains the total race time in the format of HH:MM:SS.

Example Input/Output 1:
Input:
3
00111000
01001111
01000100

Output:
00:03:23

Explanation:
1st lap: 00111000 -> 56 seconds.
2nd lap: 01001111 -> 79 seconds.
3rd lap: 01000100 -> 68 seconds.
So the total time is 203 seconds.
Hence the output is 00:03:23.

Example Input/Output 2:
Input:
6
01110001
10001100
10111100
11010100
10101001
10001100

Output:
00:16:02'''

#My code:
'''n = 6
raw_list = ['01110001','10001100','10111100','11010100','10101001','10001100']
print(raw_list)
converted_list = []
for i in range(n):
    converted_list.append(int(raw_list[i],2))
print(converted_list)
total_sum = sum(converted_list)
minutes_sum = total_sum // 60
seconds_sum = total_sum-(minutes_sum*60)
print(minutes_sum)
print(seconds_sum)
print(f"00:{minutes_sum}:{seconds_sum}")'''

# 203
# 3*60 = 180
# 203-180 = 23

#Revised Code:
n = 3
raw_list = ['00111000','01001111','01000100']

converted_list = []
for binary_string in raw_list:
    converted_list.append(int(binary_string, 2))

total_seconds = sum(converted_list)
hours = total_seconds // 3600
remaining_seconds_after_hours = total_seconds % 3600
minutes = remaining_seconds_after_hours // 60
seconds = remaining_seconds_after_hours % 60
formatted_output = f"{hours:02d}:{minutes:02d}:{seconds:02d}"
print(formatted_output)

# Solved on July 23 2025
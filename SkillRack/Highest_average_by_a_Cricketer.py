# Constraints:
    # Calculate the best average of the player and display his total runs
    # A player would have not exceeded 20 matches
    # If two players have same average then display the player's score with his total runs
    # If -10 is passed then print invalid

player_a = list(map(int, input().split(" ")));
player_b = list(map(int, input().split(" ")));

if any(num < 0 for num in player_a + player_b):
    print("Invalid")
else:
    avg_1 = sum(player_a) / len(player_a)
    avg_2 = sum(player_b) / len(player_b)
    if avg_1 > avg_2:
        print(sum(player_a))
    else:
        print(sum(player_b))   # Works perfectly Problem Solved on July 20 2025

#Without using any [re-writing my code]
'''player_a = list(map(int, input().split()))
player_b = list(map(int, input().split()))

invalid = False
for num in player_a:
    if num < 0:
        invalid = True
        break

if not invalid:
    for num in player_b:
        if num < 0:
            invalid = True
            break

if invalid:
    print("Invalid")
else:
    avg_1 = sum(player_a) / len(player_a)
    avg_2 = sum(player_b) / len(player_b)
    if avg_1 > avg_2:
        print(sum(player_a))
    else:
        print(sum(player_b))'''




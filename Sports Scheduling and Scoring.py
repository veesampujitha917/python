
matches = []

while True:
    print("\n1.Schedule Match  2.View Matches  3.Exit")
    choice = int(input("Enter choice: "))

    if choice == 1:
        team1 = input("Enter Team 1: ")
        team2 = input("Enter Team 2: ")
        score1 = int(input("Enter Team 1 Score: "))
        score2 = int(input("Enter Team 2 Score: "))
        if score1 > score2:
            result = team1 + " Wins"
        elif score2 > score1:
            result = team2 + " Wins"
        else:
            result = "Match Draw"
        matches.append([team1, team2, result])
        print("Match Result:", result)
    elif choice == 2:
        for match in matches: print(match)
    else:
        break

   

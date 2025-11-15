import random

print("----- TREASURE HUNT GAME -----")
print("Treasure is hidden on a 5x5 grid (rows & columns: 1 to 5).")

# Random treasure position
treasure_row = random.randint(1, 5)
treasure_col = random.randint(1, 5)

while True:
    try:
        row = int(input("Enter row (1-5): "))
        col = int(input("Enter column (1-5): "))
    except ValueError:
        print("Invalid input! Enter numbers 1 to 5.")
        continue

    if not (1 <= row <= 5 and 1 <= col <= 5):
        print("Coordinates must be between 1 and 5.")
        continue

    # Check distance
    distance = abs(treasure_row - row) + abs(treasure_col - col)

    if distance == 0:
        print("🎉 Congratulations! You found the treasure!")
        break
    elif distance == 1:
        print("🔥 Hot! You are very close!")
    elif distance == 2:
        print("😊 Warm! Getting nearer...")
    else:
        print("❄️ Cold! Still far away...")

    print("---------------------------")
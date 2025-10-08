import random

# print("\u25CF \u250C \u2500 \u2510 \u2502 \u2514 \u2518")
# ● ┌ ─ ┐ │ └ ┘

"┌─────────┐"
"│         │"
"│         │"
"│         │"
"└─────────┘"

dices = {
     1 : ("┌─────────┐",
          "│         │",
          "│    ●    │",
          "│         │",
          "└─────────┘"),
     2 : ("┌─────────┐",
          "│  ●      │",
          "│         │",
          "│      ●  │",
          "└─────────┘"),   
     3 : ("┌─────────┐",
          "│  ●      │",
          "│    ●    │",
          "│      ●  │",
          "└─────────┘"),     
     4 : ("┌─────────┐",
          "│ ●     ● │",
          "│         │",
          "│ ●     ● │",
          "└─────────┘"),        
     5 : ("┌─────────┐",
          "│ ●     ● │",
          "│    ●    │",
          "│ ●     ● │",
          "└─────────┘"),       
     6 : ("┌─────────┐",
          "│ ●     ● │",
          "│ ●     ● │",
          "│ ●     ● │",
          "└─────────┘"),             
          }

dice =[]
total =0
dice_num = int(input("Enter number of dice? :"))

for die in range(dice_num):
    dice.append(random.randint(1,6))
print(f"Dices rolled : {dice}")

# it will print all in new line
# for die in range(dice_num):
#     for line in dices.get(dice[die]):
#         print(line)

#  it will print in the same line

for line in range(5):
    for die in dice:
        print(dices.get(die)[line] , end ="")
    print()    

for die in dice:
    total += die
print(f"Total:{total}")    

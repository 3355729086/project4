

from pathlib import Path
import matplotlib.pyplot as plt
import random
class SpaceExplorer:
    def __init__(self,explorer_name):
        self.explorer_name = explorer_name
        self.planets=["Mars","Jupiter","Saturn","Venus"]
        self.space_objects=["Star", "Moon", "Comet", "Asteroid"]
        self.discoveries=[]
        self.color=["red", "blue", "yellow", "green"]
    def explore_space(self):
        all_objects=self.planets+self.space_objects
        discovered_objects=random.choice(all_objects)
        select_color=random.choice(self.color)
        self.discoveries.append((discovered_objects,select_color))
        print("You discovered:", discovered_objects)

    def view_discoveries(self):

        if len(self.discoveries) == 0:
            print("You have not discovered anything.")

        else:
            for item in self.discoveries:
                print(item[0], "Color:", item[1])
    def display_space(self):
                if len(self.discoveries) == 0:
                    print("Explore space first to discover objects!")
                    return

                plt.figure(figsize=(12, 8))
                ax = plt.gca()
                ax.set_facecolor("midnightblue")

                # Draw background stars first
                for i in range(60):
                    x = random.randint(0, 100)
                    y = random.randint(0, 100)
                    plt.scatter(x, y, color="white", s=12)

                # Draw the discovered space objects
                for i in range(len(self.discoveries)):
                    x = random.randint(10, 90)
                    y = random.randint(15, 85)

                    color = random.choice(self.color)

                    # Use much larger circles
                    size = random.randint(1800, 3500)

                    plt.scatter(
                        x, y,
                        s=size,
                        color=color,
                        edgecolors="white",
                        linewidths=2,
                        zorder=2
                    )

                    # Larger labels underneath each object
                    plt.text(
                        x, y - 12,
                        self.discoveries[i], color="white",
                        ha="center",
                        fontsize=12,
                        fontweight="bold",
                        zorder=3
                    )

                plt.title(
                    self.explorer_name + "'s Space Discoveries",
                    color="white",
                    fontsize=20,
                    fontweight="bold",
                    pad=20
                )

                plt.xlim(0, 100)
                plt.ylim(0, 100)
                plt.axis("off")
                plt.tight_layout()
                plt.show()



    def save_discoveries(self):
        path_file=Path("space_discoveries.txt")
        with path_file.open("w") as f:
            f.write(explorer_name)
            for item in self.discoveries:
                f.write(item[0] + item[1])



print("Your discoveries have been saved!")
explorer_name=input("Please enter your name: ")
explorer=SpaceExplorer(explorer_name)
print(f'\nWelcome to Space Explorer,", {explorer_name}!')
print("Let's explore the universe!")

while True:
    print("1. Explore Space")
    print("2. View Discoveries")
    print("3. Display Space Scene")
    print("4. Save and Quit")
    choice = input("Enter your choice: ")
    if choice == "1":
        explorer.explore_space()
    elif choice == "2":
        explorer.view_discoveries()
    elif choice == "3":
        explorer.display_space()
    elif choice == "4":
        explorer.save_discoveries()
        explorer.display_space()
        print("Mission Complete!")
        break
    else:
        print("Invalid choice!")


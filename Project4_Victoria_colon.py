import random
from pathlib import Path
import matplotlib.pyplot as plt
class SpaceExplorer:
    def __init__(self,explorer_name):
        self.name=explorer_name
        self.planets=["Mars", "Jupiter", "Saturn", "Neptune", "Venus"]
        self.space_objects=["stars","moons","comets", "asteroids"]
        self.discoveries = []
        self.colors=["Red","Orange","Yellow","Green","Blue","Purple","Pink"]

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

            color = random.choice(self.colors)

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
                self.discoveries[i],
                color="white",
                ha="center",
                fontsize=12,
                fontweight="bold",
                zorder=3
            )

        plt.title(
            self.name + "'s Space Discoveries",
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

#space1 = SpaceExplorer()
name = input("enter name: ")
explorer=SpaceExplorer(name)
print("Welcome", name)
while True:
    explore = int(input("Enter a number:\n1.Explore space\n2.View discoveries\n3.Display space scene\n4.Save and quit\nEnter here:  "))
    if explore == 1:
        found_object=None
        if random.randint(0, 1)==1:
            found_object=random.choice(explorer.planets)
        else:
            found_object=random.choice(explorer.space_objects)
        color=random.choice(explorer.colors)
        print(color, found_object)
        explorer.discoveries.append(f"{color} {found_object}")
    elif explore == 2:
        if len(explorer.discoveries) == 0:
            print("No discoveries")
        else:
            for discovery in explorer.discoveries:
                print(discovery)
    elif explore == 3:
        explorer.display_space()
    elif explore == 4:
        save_discoveries = Path("space_discoveries.txt")
        save_discoveries.write_text(explorer.name+"\n")
        with save_discoveries.open("a") as file:
            for discovery in explorer.discoveries:
                file.write(discovery)
                file.write("\n")
        print("Mission Complete")
        break

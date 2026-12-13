import matplotlib.pyplot as plt
import math
from random import randint


#----------------------------------------
# Function to read and filter the data
#----------------------------------------

def display(filepath):

    # Open the input file
    f = open(filepath, 'r')

    # Read the header
    line = f.readline()

    # Create lists for each sample site
    liste_colon = []
    liste_caecum = []
    liste_ileum = []

    # Read all the data
    line = f.readline()

    while line != "":

        # Remove the line break
        line = line.replace("\n", "").replace("\r", "")

        # Split the columns
        colonne = line.split(";")

        # Check that the line contains all the columns
        if len(colonne) >= 10:

            # Filter the data according to the sample site
            if colonne[8] == "Colon":
                liste_colon.append(colonne)

            elif colonne[8] == "Caecum" and colonne[5] == "0":
                liste_caecum.append(colonne)

            elif colonne[8] == "Ileum" and colonne[5] == "0":
                liste_ileum.append(colonne)

        line = f.readline()

    # Close the input file
    f.close()

    #----------------------------------------
    # Prepare the fecal data
    #----------------------------------------

    liste_colon_finale = []

    for line in liste_colon:

        liste_colon_finale.append([
            line[1],   # Mouse ID
            line[2],   # Treatment
            line[5],   # Experimental day
            line[9]    # Live bacteria count
        ])

    #----------------------------------------
    # Prepare the caecal data
    #----------------------------------------

    liste_caecum_finale = []

    for line in liste_caecum:

        liste_caecum_finale.append([
            line[2],   # Treatment
            line[9]    # Live bacteria count
        ])

    #----------------------------------------
    # Prepare the ileal data
    #----------------------------------------

    liste_ileum_finale = []

    for line in liste_ileum:

        liste_ileum_finale.append([
            line[2],   # Treatment
            line[9]    # Live bacteria count
        ])

    #----------------------------------------
    # Create the output CSV files
    #----------------------------------------

    # Fecal data
    f = open("output/fecal.csv", "w")

    f.write("mouse_ID;treatment;experimental_day;counts_live_bacteria\n")

    for line in liste_colon_finale:
        f.write(";".join(line) + "\n")

    f.close()

    # Caecal data
    f = open("output/caecum.csv", "w")

    f.write("treatment;counts_live_bacteria\n")

    for line in liste_caecum_finale:
        f.write(";".join(line) + "\n")

    f.close()

    # Ileal data
    f = open("output/ileum.csv", "w")

    f.write("treatment;counts_live_bacteria\n")

    for line in liste_ileum_finale:
        f.write(";".join(line) + "\n")

    f.close()


#----------------------------------------
# Function to create the fecal graph
#----------------------------------------

def create_fecal_graph(filepath):

    # Open the filtered CSV file
    f = open(filepath, 'r')

    # Read the header
    line = f.readline()

    # Create lists for each treatment
    liste_antibiotic = []
    liste_placebo = []

    # Read all the data
    line = f.readline()

    while line != "":

        # Remove the line break
        line = line.replace("\n", "").replace("\r", "")

        # Split the columns
        colonne = line.split(";")

        # Read the data
        mouse = colonne[0]
        treatment = colonne[1]
        day = int(colonne[2])
        bacteria = float(colonne[3])

        # Calculate the logarithm
        bacteria = math.log10(bacteria)

        # Store mouse ID, day and bacteria quantity
        if treatment == "Antibiotic":
            liste_antibiotic.append([mouse, day, bacteria])

        elif treatment == "Placebo":
            liste_placebo.append([mouse, day, bacteria])

        line = f.readline()

    # Close the file
    f.close()

    #----------------------------------------
    # Create the graph
    #----------------------------------------

    figure1, axes1 = plt.subplots()

    # Get the mouse identifiers
    liste_mice = []

    for line in liste_antibiotic:
        if line[0] not in liste_mice:
            liste_mice.append(line[0])

    for line in liste_placebo:
        if line[0] not in liste_mice:
            liste_mice.append(line[0])

    # Draw each mouse curve
    for mouse in liste_mice:

        donnees = []
        treatment_mouse = ""

        for line in liste_antibiotic:
            if line[0] == mouse:
                donnees.append([line[1], line[2]])
                treatment_mouse = "Antibiotic"

        for line in liste_placebo:
            if line[0] == mouse:
                donnees.append([line[1], line[2]])
                treatment_mouse = "Placebo"

        # Sort the measurements by experimental day
        donnees.sort()

        jours_souris = []
        valeurs_souris = []

        for line in donnees:
            jours_souris.append(line[0])
            valeurs_souris.append(line[1])

        # Select the color according to the treatment
        if treatment_mouse == "Antibiotic":
            couleur = "lightcoral"
        else:
            couleur = "blue"

        axes1.plot(
            jours_souris,
            valeurs_souris,
            color=couleur,
            alpha=0.35,
            linewidth=1
        )

    #----------------------------------------
    # Calculate minimum, maximum and mean
    # for each experimental day
    #----------------------------------------

    jours_antibiotic = []
    minimum_antibiotic = []
    maximum_antibiotic = []
    moyenne_antibiotic = []

    jours_placebo = []
    minimum_placebo = []
    maximum_placebo = []
    moyenne_placebo = []

    # Process antibiotic data
    jours = []

    for line in liste_antibiotic:
        if line[1] not in jours:
            jours.append(line[1])

    jours.sort()

    for jour in jours:

        valeurs = []

        for line in liste_antibiotic:
            if line[1] == jour:
                valeurs.append(line[2])

        jours_antibiotic.append(jour)
        minimum_antibiotic.append(min(valeurs))
        maximum_antibiotic.append(max(valeurs))
        moyenne_antibiotic.append(sum(valeurs) / len(valeurs))

    # Process placebo data
    jours = []

    for line in liste_placebo:
        if line[1] not in jours:
            jours.append(line[1])

    jours.sort()

    for jour in jours:

        valeurs = []

        for line in liste_placebo:
            if line[1] == jour:
                valeurs.append(line[2])

        jours_placebo.append(jour)
        minimum_placebo.append(min(valeurs))
        maximum_placebo.append(max(valeurs))
        moyenne_placebo.append(sum(valeurs) / len(valeurs))

    #----------------------------------------
    # Draw the minimum-maximum areas
    #----------------------------------------

    axes1.fill_between(
        jours_antibiotic,
        minimum_antibiotic,
        maximum_antibiotic,
        color="lightcoral",
        alpha=0.3,
        label="Antibiotic range"
    )

    axes1.fill_between(
        jours_placebo,
        minimum_placebo,
        maximum_placebo,
        color="blue",
        alpha=0.2,
        label="Placebo range"
    )

    # Draw the mean curves
    axes1.plot(
        jours_antibiotic,
        moyenne_antibiotic,
        color="red",
        linestyle="--",
        linewidth=2,
        label="Antibiotic mean"
    )

    axes1.plot(
        jours_placebo,
        moyenne_placebo,
        color="darkblue",
        linestyle="--",
        linewidth=2,
        label="Placebo mean"
    )

    # Add the title and axis labels
    axes1.set_title("Fecal live bacteria")
    axes1.set_xlabel("Experimental day (day 21 = 0)")
    axes1.set_ylabel("log10(live bacteria/wet g)")

    # Add the legend and grid
    axes1.legend()
    axes1.grid()

    # Save the graph
    figure1.savefig("images/fecal.png", dpi=200)

    plt.close(figure1)


#----------------------------------------
# Function to create a boxplot
#----------------------------------------

def create_boxplot(filepath, title, imagepath):

    # Open the filtered CSV file
    f = open(filepath, 'r')

    # Read the header
    line = f.readline()

    # Create lists for each treatment
    liste_antibiotic = []
    liste_placebo = []

    # Read all the data
    line = f.readline()

    while line != "":

        # Remove the line break
        line = line.replace("\n", "").replace("\r", "")

        # Split the columns
        colonne = line.split(";")

        # Read the treatment and bacteria quantity
        treatment = colonne[0]
        bacteria = float(colonne[1])

        # Calculate the logarithm
        bacteria = math.log10(bacteria)

        # Store the value according to the treatment
        if treatment == "Antibiotic":
            liste_antibiotic.append(bacteria)

        elif treatment == "Placebo":
            liste_placebo.append(bacteria)

        line = f.readline()

    # Close the file
    f.close()

    #----------------------------------------
    # Create random positions for the points
    #----------------------------------------

    x_placebo = []
    x_antibiotic = []

    for i in range(len(liste_placebo)):
        x_placebo.append(1 + randint(-10, 10) / 100)

    for i in range(len(liste_antibiotic)):
        x_antibiotic.append(2 + randint(-10, 10) / 100)

    #----------------------------------------
    # Draw the boxplots
    #----------------------------------------

    figure2, axes2 = plt.subplots()

    box = axes2.boxplot(
        [liste_placebo, liste_antibiotic],
        positions=[1, 2],
        patch_artist=True
    )

    # Color the boxes
    box['boxes'][0].set(facecolor="blue", alpha=0.3)
    box['boxes'][1].set(facecolor="lightcoral", alpha=0.4)

    # Draw the individual samples
    axes2.plot(
        x_antibiotic,
        liste_antibiotic,
        linestyle="None",
        marker="o",
        color="lightcoral",
        alpha=0.7,
        label="Antibiotic"
    )

    axes2.plot(
        x_placebo,
        liste_placebo,
        linestyle="None",
        marker="o",
        color="blue",
        alpha=0.7,
        label="Placebo"
    )

    # Add the title and axis labels
    axes2.set_title(title)
    axes2.set_xlabel("Treatment")
    axes2.set_ylabel("log10(live bacteria/wet g)")

    # Set the treatment names on the horizontal axis
    axes2.set_xticks([1, 2])
    axes2.set_xticklabels(["Placebo", "Antibiotic"])

    # Add the legend and grid
    axes2.legend()
    axes2.grid(axis="y")

    # Save the graph
    figure2.savefig(imagepath, dpi=200)

    plt.close(figure2)


#----------------------------------------
# Main program
#----------------------------------------

display("input/data_real.csv")

create_fecal_graph("output/fecal.csv")

create_boxplot(
    "output/caecum.csv",
    "Caecal live bacteria",
    "images/caecum.png"
)

create_boxplot(
    "output/ileum.csv",
    "Ileal live bacteria",
    "images/ileum.png"
)

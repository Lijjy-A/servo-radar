import serial
import math
import os
import matplotlib.pyplot as plt

# PROJECT DESCRIPTION

print("\n\n\n\n\n\n")
print("This project builds a makeshift radar using an Arduino, an ultrasonic sensor, and a servo motor that sweeps back and forth to detect objects and their direction of motion. Each angle/distance reading is logged")
print("to a spreadsheet (CSV file), and Python is used to analyze the data and compare the radar's performance to real world radar systems.")

#Which USB Port Aurdino is plugged in

PORT = "COM4"
BAUD = 9600      # Speed, must match Aurdinos IDE when first executing the script (Default is 9600)


#Options for the User, infinite loop

while True:
    print("\nWhat would you like to do?")
    print("1. Start a new radar sweep")
    print("2. View data from the last sweep")
    print("3. Compare this radar's data to real radar specs")
    print("4. Exit")

    choice = input("Enter your choice (1-4): ")

    if choice == "1":

        #Asks the user how many readings to collect

        answer = input("How many readings do you want to collect? ")

        

        if not answer.isdigit():
            print("Please enter a whole number.")
            continue                    #Goes back to the menu

        num_readings = int(answer)

        #Runs a Sweep

        print("\nStarting radar sweep... reading angle/distance data from the serial port.")

        ser = serial.Serial(PORT, BAUD, timeout=2)          #Opens connection to the Aurdino. Named "ser", and then  wait 2 seconds

        file = open("sweep_data.csv", "w")
        file.write("angle,distance\n")


            #Collect the number of readings the user chose

        for i in range(num_readings):
            line = ser.readline().decode(errors="ignore").strip()

            if "," not in line:         #Skips lines without comma
                continue

            parts = line.split(",")
            if len(parts) != 2:         #Skip Lines that are longer than 2 
                continue

            if not parts[0].isdigit() or not parts[1].isdigit():    #Skips lines that aren't numbers
                continue

            #Converts data text from Aurdino into real numbers

            angle = int(parts[0])
            distance = int(parts[1])

            #A distance of 0 means the sensor got no echo (nothing in range), so skip it

            if distance == 0:
                continue

            #The sensor is only rated for about 400 cm, so anything farther is corrupted data (sometimes the aurdiono bugs)

            if distance > 400:
                continue

            print(angle, distance)

            file.write(str(angle) + "," + str(distance) + "\n")     #store data



        #end connection with aurdino

        ser.close()
        file.close()
        print("Sweep finished.")

    elif choice == "2":

        

        if not os.path.exists("sweep_data.csv"):
            print("\nNo sweep data yet. Run option 1 first.")
            continue

        print("\nLoading sweep_data.csv... displaying the radar plot.")

        angles = []
        distances = []

        file = open("sweep_data.csv", "r")
        for line in file:
            parts = line.strip().split(",")
            if parts[0].isdigit():
                angles.append(int(parts[0]))
                distances.append(int(parts[1]))

        file.close()

        

        if len(angles) == 0:
            print("The file has no readings in it. Try running another sweep.")
            continue

        #Polar plots need angles in radians instead of degrees

        angles_rad = []
        for a in angles:
            angles_rad.append(math.radians(a))

        #Radar style plot, only showing 0 to 180 degrees

        plt.figure(figsize=(8, 6))                      #Makes the window bigger
        ax = plt.subplot(projection="polar")
        ax.scatter(angles_rad, distances, s=10)         #s=10 makes the dots smaller
        ax.set_thetamin(0)
        ax.set_thetamax(180)
        ax.set_rmax(400)                                #Sensor range is about 400 cm
        ax.set_rticks([100, 200, 300, 400])             #Only label every 100 cm
        ax.set_rlabel_position(90)                      #Moves the distance labels to the 90 degree line so they don't pile up
        ax.set_title("Radar Sweep (distance in cm)")
        plt.show()

    elif choice == "3":

        print("\nComparing this radar's range and resolution to commercial radar specs.")

        #Load the distances from the last sweep

        distances = []

        

        try:
            file = open("sweep_data.csv", "r")
        except FileNotFoundError:
            print("No sweep data yet. Run option 1 first.")
            continue

        for line in file:
            parts = line.strip().split(",")
            if parts[0].isdigit():
                distances.append(int(parts[1]))
        file.close()

        if len(distances) == 0:
            print("The file has no readings in it. Try running another sweep.")
            continue

        

        our_range_m = max(distances) / 100

        
        #The commercial numbers from "https://www.roc.noaa.gov/public-documents/wsr88d/NEXRAD-Technical-Information.pdf" 

        ranges = {"Our radar": our_range_m, "Car radar": 250, "NEXRAD weather radar": 230000}      #Max range in meters
        range_res = {"Our radar": 0.01, "Car radar": 0.1, "NEXRAD weather radar": 250}              #Range resolution in meters
        angle_res = {"Our radar": 15, "Car radar": 2, "NEXRAD weather radar": 1}                    #Angle resolution in degrees

        

        print("")
        for name in ranges:
            print(name + ": range " + str(ranges[name]) + " m, range resolution " + str(range_res[name]) + " m, angle resolution " + str(angle_res[name]) + " degrees")

        #How many times farther can the real radars see than ours?

        print("")
        for name in ranges:
            if name != "Our radar":
                print(name + " sees about " + str(round(ranges[name] / our_range_m)) + " times farther than ours.")

    elif choice == "4":
        print("\nExiting program. Goodbye!")
        break

    else:
        print("\nInvalid choice. Please enter a number between 1 and 4.")
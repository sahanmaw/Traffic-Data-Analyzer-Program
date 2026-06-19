#Author: Sahanma M. Wimalasena
#Date: 24/12/2024

print ('Traffic_Data_Analysis_Program')

# Task A: Input Validation
def validate_date_input():
    """
    Prompts the user for a date in DD MM YYYY format, validates the input for:
    - Correct data type
    - Correct range for day, month, and year
    """
    day = None
    month = None
    year = None
    
    while True:
        try:
            # Ask for day if not already valid
            if day is None:
                day = int(input("Please enter the day of the survey in the format DD: "))
                if day < 1 or day > 31:
                    print("Out of range - values must be in the range 1 to 31.")
                    day = None  # To reset day to ask again
                    continue

            # Ask for month if not already valid
            if month is None:
                month = int(input("Please enter the month of the survey in the format MM: "))
                if month < 1 or month > 12:
                    print("Out of range - values must be in the range 1 to 12.")
                    month = None  # To reset month to ask again
                    continue

            # Ask for year if not already valid
            if year is None:
                year = int(input("Please enter the year of the survey in the format YYYY: "))
                if year < 2000 or year > 2024:
                    print("Out of range - values must range from 2000 to 2024.")
                    year = None  # To reset year to ask again
                    continue

            # Validate the number of days in the month
            if month in [1, 3, 5, 7, 8, 10, 12]:  # Months with 31 days
                m_days = 31
            elif month == 2:
                if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):  # Check if it's a leap year
                    m_days = 29
                else:
                    m_days = 28
            else:
                m_days = 30

            if day > m_days:
                print(f"The month {month} in year {year} does not have {day} days.")
                day = None  # To reset day to ask again
                continue

            return day, month, year
        
        except ValueError:
            print("Integer required.")  # Display if input is not an integer/empty inputs


# Task B: Processed Outcomes
import csv

def process_csv_data(file_path, day, month, year):
    """
    Processes the CSV data for the selected date and extracts:
    - Total vehicles
    - Total trucks
    - Total electric vehicles
    - Two-wheeled vehicles, and other requested metrics
    """
    total_vehicles = 0
    total_trucks = 0
    total_electric_vehicles = 0
    total_two_wheeled_vehicles = 0
    buses_north_elm = 0
    non_turning_vehicles = 0
    total_speeding_vehicles = 0
    total_vehicles_elm = 0
    total_vehicles_hanley = 0
    scooters_elm = 0
    hours_of_rain = 0
    total_bicycles = 0
    rainy_hours = []  # List to store unique hours of rain
    hourly_count = {}  # Dictionary to track vehicles by hour

    try:
        with open(file_path, 'r') as file:
            csv_reader = csv.DictReader(file)  # Reads the CSV as a dictionary

            for row in csv_reader:
                total_vehicles += 1

                # Count trucks
                if row["VehicleType"] == "Truck":
                    total_trucks += 1

                # Count electric vehicles
                if row["elctricHybrid"].upper() == "TRUE":
                    total_electric_vehicles += 1

                # Count two-wheeled vehicles
                if row["VehicleType"] in ["Bicycle", "Motorcycle", "Scooter"]:
                    total_two_wheeled_vehicles += 1

                # Count buses heading north at Elm Avenue/Rabbit Road
                if row["JunctionName"] == "Elm Avenue/Rabbit Road" and row["travel_Direction_out"] == "N" and row[
                    "VehicleType"] == "Buss":
                    buses_north_elm += 1

                # Count vehicles that do not turn
                if row["travel_Direction_in"] == row["travel_Direction_out"]:
                    non_turning_vehicles += 1

                # Count speeding vehicles
                if int(row["VehicleSpeed"]) > int(row["JunctionSpeedLimit"]):
                    total_speeding_vehicles += 1

                # Count vehicles at Elm Avenue/Rabbit Road
                if row["JunctionName"] == "Elm Avenue/Rabbit Road":
                    total_vehicles_elm += 1
                    # Count scooters at Elm Avenue/Rabbit Road
                    if row["VehicleType"] == "Scooter":
                        scooters_elm += 1

                # Count vehicles at Hanley Highway/Westway
                if row["JunctionName"] == "Hanley Highway/Westway":
                    total_vehicles_hanley += 1

                # Count bicycles
                if row["VehicleType"] == "Bicycle":
                    total_bicycles += 1

                # Count hourly traffic at Hanley Highway/Westway
                if row["JunctionName"] == "Hanley Highway/Westway":
                    hour = row["timeOfDay"].split(":")[0]
                    if hour in hourly_count:
                        hourly_count[hour] += 1
                    else:
                        hourly_count[hour] = 1

                # Count hours of rain
                if row["Weather_Conditions"] in ['Heavy Rain', 'Light Rain']:
                    hour = row["timeOfDay"].split(":")[0]
                    if hour not in rainy_hours:
                        rainy_hours.append(hour)

        # Find the busiest hours of the day based on vehicle counts
        if hourly_count:
            max_traffic = max(hourly_count.values())
        peak_hours = [hour for hour, count in hourly_count.items() if count == max_traffic]
        peak_hour_times = [f"Between {hour}:00 and {int(hour) + 1}:00" for hour in peak_hours]

        hours_of_rain = len(rainy_hours)
        average_bikes_per_hour = round(total_bicycles / 24)

        if total_vehicles > 0:
            percentage_trucks = round((total_trucks / total_vehicles) * 100)
            percentage_scooters_elm = round((scooters_elm / total_vehicles_elm) * 100)
        else:
            percentage_trucks = 0
            percentage_scooters_elm = 0

        # Prepare results as a list of formatted strings
        results = [
            f"\nData file selected is {file_path}",
            f"The total number of vehicles recorded for this date is {total_vehicles}",
            f"The total number of trucks recorded for this date is {total_trucks}",
            f"The total number of electric vehicles for this date is {total_electric_vehicles}",
            f"The total number of two-wheeled vehicles for this date is {total_two_wheeled_vehicles}",
            f"The total number of Buses leaving Elm Avenue/Rabbit Road heading North is {buses_north_elm}",
            f"The total number of vehicles through both junctions not turning left or right is {non_turning_vehicles}",
            f"The percentage of total vehicles recorded that are trucks for this date is  {percentage_trucks}%",
            f"The average number of Bikes per hour for this date is {average_bikes_per_hour}",
            f"The total number of Vehicles recorded as over the speed limit for this date is {total_speeding_vehicles}",
            f"The total number of vehicles recorded through Elm Avenue/Rabbit Road junction is  {total_vehicles_elm}",
            f"The total number of vehicles recorded through Hanley Highway/Westway junction is {total_vehicles_hanley}",
            f"{percentage_scooters_elm}% of vehicles recorded through Elm Avenue/Rabbit Road are scooters.",
            f"The highest number of vehicles in an hour on Hanley Highway/Westway is {max_traffic}",
            f"The most vehicles through Hanley Highway/Westway were recorded {', '.join(peak_hour_times)}",
            f"The number of hours of rain for this date is {hours_of_rain}\n",
            "***************************"
        ]
        return results

    except FileNotFoundError:  # Handle missing file error
        print(f"Error: The file traffic_data{day:02}{month:02}{year}.csv was not found.")
        return []
    except Exception as e:  # Handle other errors
        print(f"An unexpected error occurred: {e}")
        return [f"Error: {e}"]


def display_outcomes(results):
    """
    Displays the calculated outcomes in a clear and formatted way.
    """
    for line in results:
        print(line)


# Task C: Save Results to Text File
def save_results_to_file(results, file_name="results.txt"):
    """
    Saves the processed outcomes to a text file and appends if the program loops.
    """
    with open(file_name, "w") as file:
        for line in results:
            file.write(line + "\n")


# Task D: Histogram Display
import tkinter as tk

class HistogramApp:
    def __init__(self, traffic_data, date):
        """
        Initializes the histogram application with the traffic data and selected date.
        """
        self.traffic_data = traffic_data
        self.date = date
        self.root = tk.Tk() # Initialize the Tkinter root window
        self.canvas = None  # Will hold the canvas for drawing

    def setup_window(self):
        """
        Sets up the Tkinter window and canvas for the histogram.
        """
        self.root.title(f"Traffic Data Histogram - {self.date}") # The window title
        self.root.geometry("1330x650")
        self.canvas = tk.Canvas(self.root, width=1330, height=650, bg="white")
        self.canvas.pack() # Add the canvas to the root window

    def draw_histogram(self):
        """
        Draws the histogram with axes, labels, and bars.
        """
        hours = [f"{hour}" for hour in range(24)]  # A list of hour labels (0 to 23)

        # Extract traffic data for Elm Avenue for each hour, defaulting to 0 if no data is present
        elm_traffic = [self.traffic_data["Elm"].get(hour, 0) for hour in range(24)]

        # Extract traffic data for Hanley Highway for each hour, defaulting to 0 if no data is present
        hanley_traffic = [self.traffic_data["Hanley"].get(hour, 0) for hour in range(24)]

        # Find the maximum traffic value among both locations to scale the histogram appropriately
        max_traffic = max(max(elm_traffic), max(hanley_traffic), 1)  # Avoid division by zero

        # Define scaling factors and dimensions
        bar_width = 17
        bar_spacing = 35
        left_margin = 50
        top_margin = 150
        graph_height = 400

        x_axis_offset = 2  # Offset for the X-axis

        # Format the date to DD/MM/YYYY
        formatted_date = f"{self.date[:2]}/{self.date[2:4]}/{self.date[4:]}"

        # Add the title to the canvas
        self.canvas.create_text((left_margin + (24 * (bar_width + bar_spacing))) / 2, top_margin - 100,
                                text=f"Histogram of Vehicle Frequency per Hour ({formatted_date})",
                                font=("Arial", 18, "bold"), anchor=tk.CENTER, fill="black")

        # Draw X-axis
        self.canvas.create_line(left_margin, top_margin + graph_height + x_axis_offset,
                                left_margin + 24 * (bar_width + bar_spacing), top_margin + graph_height + x_axis_offset,
                                width=2, fill="grey")

        # Draw Y-axis
        self.canvas.create_line(left_margin, top_margin + x_axis_offset,
                                left_margin, top_margin + graph_height + x_axis_offset,
                                width=2, fill="grey")

        # Draw Y-axis label
        self.canvas.create_text(left_margin - 20, top_margin + graph_height / 2,
                                text="Number of Vehicles", font=("Arial", 15, "bold"),
                                anchor=tk.CENTER, angle=90, fill="black")

        # Draw X-axis label
        self.canvas.create_text(left_margin + 12 * (bar_width + bar_spacing), top_margin + graph_height + 40,
                                text="Time of Day in hours 00:00 to 24:00", font=("Arial", 15, "bold"),
                                anchor=tk.CENTER, fill="black")

        # Plot data for Elm Avenue/Rabbit Road
        for i, count in enumerate(elm_traffic):
            x0 = left_margin + x_axis_offset + i * (bar_width + bar_spacing)
            y0 = top_margin + graph_height - (count / max_traffic) * graph_height
            x1 = x0 + bar_width + x_axis_offset
            y1 = top_margin + graph_height
            self.canvas.create_rectangle(x0, y0, x1, y1, fill="#4682B4", outline="#4682B4")

            # Display value above the Elm bar
            self.canvas.create_text(x0 + bar_width / 2, y0 - 10, text=str(count), font=("Arial", 10), fill="black")

        # Plot data for Hanley Highway/Westway
        for i, count in enumerate(hanley_traffic):
            x0 = left_margin + x_axis_offset + i * (bar_width + bar_spacing) + (bar_width + 3)
            y0 = top_margin + graph_height - (count / max_traffic) * graph_height
            x1 = x0 + bar_width + x_axis_offset
            y1 = top_margin + graph_height
            self.canvas.create_rectangle(x0, y0, x1, y1, fill="#ADD8E6", outline="#ADD8E6")

            # Display value above the Hanley bar
            self.canvas.create_text(x0 + bar_width / 2, y0 - 10, text=str(count), font=("Arial", 10), fill="black")

        # Add labels for hours
        for i, hour in enumerate(hours):
            x = left_margin + i * (bar_width + bar_spacing) + bar_width / 2 + 7
            y = top_margin + graph_height + 10
            self.canvas.create_text(x, y, text=hour, font=("Arial", 12), anchor=tk.N, fill="black")

    def add_legend(self):
        """
        Adds a legend to the histogram to indicate which bar corresponds to which junction.
        """
        self.canvas.create_rectangle(1050, 50, 1070, 70, fill="#4682B4", outline="black")
        self.canvas.create_text(1075, 60, text="Elm Avenue/Rabbit Rd", anchor=tk.W, font=("Arial", 12, "bold"),fill="grey")

        self.canvas.create_rectangle(1050, 75, 1070, 95, fill="#ADD8E6", outline="black")
        self.canvas.create_text(1075, 85, text="Hanley Highway/Westway", anchor=tk.W, font=("Arial", 12, "bold"),fill="grey")

    def run(self):
        """
        Runs the Tkinter main loop to display the histogram.
        """
        self.setup_window()
        self.draw_histogram()
        self.add_legend()
        self.root.mainloop()


# Task E: Code Loops to Handle Multiple CSV Files
class MultiCSVProcessor:
    def __init__(self):
        """
        Initializes the application for processing multiple CSV files.
        """
        self.current_data = None  

    def load_csv_file(self, file_path):
        """
        Loads a CSV file and processes its data.
        """
        try:
            with open(file_path, 'r') as file:
                reader = csv.DictReader(file) # Read the file as a dictionary
                data = {"Elm": {}, "Hanley": {}}
                for row in reader:
                    hour = int(row["timeOfDay"].split(":")[0])
                    junction = "Elm" if "Elm" in row["JunctionName"] else "Hanley"
                    if hour not in data[junction]:
                        data[junction][hour] = 0
                    data[junction][hour] += 1
                self.current_data = data
                print(f"Data loaded from {file_path}.")
        except FileNotFoundError:
            print(f"File {file_path} not found. Please try again.")
            self.current_data = None

    def clear_previous_data(self):
        """
        Clears data from the previous run to process a new dataset.
        """
        self.current_data = None

    def handle_user_interaction(self, date_str):
        """
        Handles user input for processing multiple files.
        """
        while True:  # Loop to handle invalid input for "load another dataset"
            user_input = input("Do you want to load another dataset? (Y/N): ").strip().upper()
            if user_input == 'Y':
                print("Loading another dataset.")
                return user_input  # Return 'Y' to indicate the user wants to load another dataset
            elif user_input == 'N':
                print("Exiting the program.")
                return user_input  # Return 'N' to indicate the user wants to exit
            else:
                print("Invalid input. Please enter 'Y' for Yes or 'N' for No.")


    def process_files(self):
        """
        Main loop for handling multiple CSV files until the user decides to quit.
        """
        self.clear_previous_data()
        while True:
            # Task A: Validate date input
            day, month, year = validate_date_input()
            date_str = f"{day:02}{month:02}{year}"

            # Task B: Process CSV data
            file_path = f"traffic_data{date_str}.csv"
            results = process_csv_data(file_path, day, month, year)
            display_outcomes(results)

            # Task C: Save results to text file
            save_results_to_file(results, file_name="results.txt")

            # Task D: Draw histogram
            self.load_csv_file(file_path)
            if self.current_data:
                app = HistogramApp(self.current_data, date_str)
                app.run()

            # Task E: Load another dataset
            user_input = self.handle_user_interaction(date_str)
            if user_input == 'N':
                break  # Exit the loop if the user chooses to exit
 
# Start the program loop
if __name__ == "__main__":
    processor = MultiCSVProcessor()  # Create an instance of MultiCSVProcessor
    processor.process_files()






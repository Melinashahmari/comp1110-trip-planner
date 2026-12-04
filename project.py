DESTINATIONS = {
    "Banff": (150, 200, 100),
    "Toronto": (180, 400, 150),
    "Mexico City": (100, 500, 100),
    "Miami": (200, 600, 150),
    "Paris": (250, 900, 200),
    "Vancouver": (180, 150, 100),
    "Tokyo": (200, 1200, 200),
    "Denver": (150, 400, 100),
    "Hong Kong": (200, 1100, 150)
}
def calculate_cost(hotel_per_night, nights, transportation, activities):
    """Calculate the total trip cost."""
    hotel_total = hotel_per_night * nights
    total_cost = hotel_total + transportation + activities
    return total_cost


def check_budget(total_cost, budget):
    """Check if the trip is within the budget."""
    if total_cost <= budget:
        return True
    else:
        return False


def find_destinations(destinations, budget):
    """Find destinations within the budget."""
    affordable_destinations = []

    for destination in destinations:
        if destinations[destination] <= budget:
            affordable_destinations.append(destination)

    return affordable_destinations



def calculate_length():
    from datetime import date
    monthDays = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
    validInput = False
    
    while (validInput == False):
        startDate = input("Please enter a valid start date in the form month/day/year as integers: ")
        endDate = input("Please enter a valid end date in the form month/day/year as integers: ")
        startDates = startDate.split("/")
        endDates = endDate.split("/")
        days_traveled = 0
        i = 1
        
        try:
            startMonth = int(startDates[0])
            startDay = int(startDates[1])
            endMonth = int(endDates[0])
            endDay = int(endDates[1])
            startYear = int(startDates[2])
            endYear = int(endDates[2])
        
            if (startMonth > 12 or startMonth < 1 or endMonth > 12 or endMonth < 1):
                print("Month is out of range")
            elif (startDay > monthDays[startMonth - 1] or  startDay < 1 or endDay > monthDays[endMonth - 1] or endDay < 1):
                print("Day is out of range")
            elif (startYear > endYear) or ((startYear == endYear) and (startMonth > endMonth)) or ((startYear == endYear) and (startMonth == endMonth) and (startDay > endDay)):
                print("Trying to travel back in time")
            else:
                validInput = True      
        except:
            print("Date is not correctly formatted")

    start_date = date(startYear, startMonth, startDay)
    end_date = date(endYear, endMonth, endDay)

    days_traveled = (end_date - start_date).days
    
    
    return days_traveled

def getBudget():
    validInput = False
    budget = 0
    while(validInput == False):
        try:
            budget = float(input("What is your budget? "))
            if (budget > 100):
                validInput = True
            else:
                print("Please enter a valid budget above 100$")
        except ValueError:
            print("Please enter a valid budget")
    return budget




def getPreferences():
    places = ["Banff", "Toronto", "Mexico City", "Miami", "Paris", "Vancouver", "Tokyo", "Denver", "Hong Kong"]
    print(f"Please choose 2 locations you enjoy:\n1) {places[0]}\n2) {places[1]}\n3) {places[2]}\n4) {places[3]}\n5) {places[4]}\n6) {places[5]}\n7) {places[6]}\n8) {places[7]}\n9) {places[8]}\n")
    choices = False
    
    while(choices == False):
        try:
            choice1 = int(input("Choice 1: "))
            choice2 = int(input("Choice 2: "))
            
            if (choice1 > 9 or choice1 < 1) or (choice2 > 9 or choice2 < 1):
                print("Please enter valid choices")
            elif (choice1 == choice2):
                print("Please enter valid choices")
            else:
                choices = True
        except ValueError:
            print("please enter valid choices\n")
    
    choice1 = places[choice1 - 1]
    choice2 = places[choice2 - 1]
            
    return choice1, choice2

def match_activities(choice1, choice2):
    activities = {
        "Banff": ["hiking", "skiing"],
        "Toronto": ["shopping", "sightseeing"],
        "Mexico City": ["museums", "sightseeing"],
        "Miami": ["swimming", "beach"],
        "Paris": ["shopping", "museums"],
        "Vancouver": ["hiking", "shopping"],
        "Tokyo": ["shopping", "sightseeing"],
        "Denver": ["hiking", "skiing"],
        "Hong Kong": ["shopping", "sightseeing"]
    }

    return activities[choice1], activities[choice2]


def recommend_destination(choice1, choice2,
                          destinations, budget):
    affordable = find_destinations(destinations, budget)

    if choice1 in affordable and choice2 in affordable:
        if destinations[choice1] <= destinations[choice2]:
            return choice1
        else:
            return choice2
    elif choice1 in affordable:
        return choice1
    elif choice2 in affordable:
        return choice2
    else:
        return None
        

def display_trip(destination, cost, activities, days):
    if destination is not None:
        print("Recommended destination:", destination)
        print("Estimated cost: $", cost)
        print("Activities:", activities)
        print("Length of trip:", days, "days")
    else:
        print("No destination fits your budget.")

def main():
    budget = getBudget()
    days = calculate_length()
    choice1, choice2 = getPreferences()

    destinations = {}

    for place in DESTINATIONS:
        hotel, transportation, activities = DESTINATIONS[place]

        destinations[place] = calculate_cost(
            hotel, days, transportation, activities
        )

    destination = recommend_destination(
        choice1, choice2, destinations, budget
    )

    if destination is not None:
        cost = destinations[destination]

        if check_budget(cost, budget):
            activities1, activities2 = match_activities(choice1, choice2)

            if destination == choice1:
                activities = activities1
            else:
                activities = activities2

            display_trip(destination, cost, activities, days)
    else:
        display_trip(None, 0, [], days)


if __name__ == "__main__":
    main()


def calculate_cost(hotel_per_night, nights, transportation, activities):
    hotel_total = hotel_per_night * nights
    total_cost = hotel_total + transportation + activities
    return total_cost

def check_budget(total_cost, budget):
    if total_cost <= budget:
        return True
    else:
        return False
  

def find_destinations(destinations, budget):
    affordable_destinations = []

    for destination in destinations:
        if destinations[destination] <= budget:
            affordable_destinations.append(destination)

    return affordable_destinations

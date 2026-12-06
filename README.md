# comp1110-trip-planner

## team members:
- Melina Shahmari
- Isaac Edwards
- Mahsa Shahmari

 #### Interactive app: [Google AI Studio - Trip Planner](https://ai.studio/apps/3543046f-61ef-4d4a-b943-7b5f317957b4)

## Description: ## Description:
- This is an application that helps users choose a suitable travel destination based on their budget, travel dates, and preferred destinations. 

## Example one:
user input:
- Budget: 1000$
- Preferred activities: Hiking and sightseeing
- Leave date: 2027-01-10
- Return date: 2027-01-15
- Preferred climate: cold

Expect output:
- cost of trip: 850$
- recommended trip: Banff
- activities on trip: Hiking and sightseeing
- length of trip: 5 days 

## Example 2:
user input:
- Budget: 2500$
- Preferred activities: swimming and relaxing
- Leave date: 2027-02-10
- Return date: 2027-02-17
- Preferred climate: warm

Expected output:
- cost of trip: Cancun
- recommended trip: 2100$
- activities on trip: swimming and relaxing
- length of trip: 7 days

## Functions:
- get_budget – Gets the user's travel budget
- calculate_length - Calculates the length of the trip
- get_preferences – Collects the user's preferred activities
- calculate_cost – Estimates the total trip cost
- check_budget– Checks whether the estimated cost fits the budget
- find_destinations – Finds destinations within the user's budget
- match_activities– Matches destinations with preferred activities
- recommend_destination – Selects the best matching destination
- display_trip – Displays the recommended destination and estimated cost

## Team responsibilities:
Melina:
- calculate_cost
- Check_budget
- find_destinations

Isaac:
- get_budget
- calculate_length
- get_preferences

Mahsa:
- match_activities
- recommend_destination
- display_trip

from api import sendMessage
from data_manager import DataManager
from pprint import pprint
import time
from datetime import datetime, timedelta


from flight_search import FlightSearch 
from flight_data import find_cheapest_flight


data_manager = DataManager()
sheet_data = data_manager.sheet_data
flight_search = FlightSearch()

for city in sheet_data:
    if city["iataCode"] == "":
        city["iataCode"] = flight_search.get_destination_code(city["city"])
        new_data = {
            "price": {
                "iataCode": city["iataCode"]
            } 
        }
        data_manager.update_sheety_data(city["id"], new_data) 

# ==================== Search for Flights ====================

tomorrow = datetime.now() + timedelta(days=1)
six_month_from_today = datetime.now() + timedelta(days=(6 * 30))

# Set your origin airport
ORIGIN_CITY_IATA = "LON"

for destination in sheet_data:
    print(f"Getting flights for {destination['city']}...")
    flights = flight_search.check_flights(
        ORIGIN_CITY_IATA,
        destination["iataCode"],
        from_time=tomorrow,
        to_time=six_month_from_today
    )
    cheapest_find = find_cheapest_flight(flights)
    
    if destination['lowestPrice'] > cheapest_find.price:
        new_data = {
            "price": {
                "lowestPrice": cheapest_find.price
            } 
        }
        data_manager.update_sheety_data(destination["id"], new_data) 
        new_message = f"Low Price alert! only {cheapest_find.price} to fly from {cheapest_find.origin_airport} to {cheapest_find.destination_airport}, on {cheapest_find.out_date} until{cheapest_find.return_date}"
        sendMessage(new_message)
        
    time.sleep(2)
 

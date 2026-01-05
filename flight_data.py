class FlightData:
    def __init__(self, price, origin_airport, destination_airport, out_date, return_date):
        self.price = price
        self.origin_airport = origin_airport
        self.destination_airport = destination_airport
        self.out_date = out_date
        self.return_date = return_date

def find_cheapest_flight(data):
    if data is None or not data['data']:
        print("No flight data")
        return FlightData("N/A", "N/A", "N/A", "N/A", "N/A")
    
    min_flight = min(data['data'], key=lambda x: x["price"]["grandTotal"])
    lowest_price = float(min_flight["price"]["grandTotal"])
    origin = min_flight["itineraries"][0]["segments"][0]["departure"]["iataCode"]
    destination = min_flight["itineraries"][0]["segments"][0]["arrival"]["iataCode"]
    out_date = min_flight["itineraries"][0]["segments"][0]["departure"]["at"].split("T")[0]
    return_date = min_flight["itineraries"][1]["segments"][0]["departure"]["at"].split("T")[0]

    cheapest_flight = FlightData(lowest_price, origin, destination, out_date, return_date)
    return cheapest_flight
   

            

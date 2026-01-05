from api import getDestinationApi,getFlightDataApi
from pprint import pprint


class FlightSearch:
    """
    Simple in-memory flight search container.

    - Get destination code and update the sheety data
    - Search for flight from your destination.
    """

    def get_destination_code(self, city_name):
        result = getDestinationApi(city_name)
        return result
    
    def check_flights(self, origin_city_code, destination_city_code, from_time, to_time):
        result = getFlightDataApi(origin_city_code, destination_city_code, from_time, to_time)
        return result

    

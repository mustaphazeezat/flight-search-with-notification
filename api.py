import requests
import os
from twilio.rest import Client
from dotenv import load_dotenv
load_dotenv()


sheety_bearer = os.getenv("SHEETY_BEARER_TOKEN")
data_endpoint = os.getenv("SHEET_ENDPOINT")

amedus_token = os.getenv("AMADEUS_API_KEY")
amedus_secret = os.getenv("AMADEUS_API_SECRET")
amedus_baseURL = "https://test.api.amadeus.com"

trillo_account_sid = os.getenv("TRILLO_SID")
trillo_auth_token = os.getenv("TRILLO_TOKEN")
trillo_from = os.getenv("TRILLO_NUMBER_FROM")
trillo_to = os.getenv("TRILLO_NUMBER_TO")

    
def getData():
    headers = {
        "Authorization": f"Basic {sheety_bearer}"
    }
    try:
        response = requests.get(url="https://api.sheety.co/f2f7f552b5eae06198ad449ba7716420/flightDeals/prices", headers=headers)
        result = response.json()
        return result["prices"]
    except requests.exceptions.RequestException as e:
        print("Network problem:", e)

def update_sheety_data_api(id, data):
    headers = {
        "Authorization": f"Basic {sheety_bearer}"
    }

    try:
        response = requests.put(url=f"{data_endpoint}/{id}", headers=headers, json=data)
        result = response.json()
        print("data updated successfully\n")
    except requests.exceptions.RequestException as e:
        print("Network problem:", e)



def getBearerToken():
    headers = {
        'Content-Type': 'application/x-www-form-urlencoded'
    }
    body = {
        'grant_type': 'client_credentials',
        'client_id': amedus_token,
        'client_secret': amedus_secret,
    }
    try:
        response = requests.post(url=f"{amedus_baseURL}/v1/security/oauth2/token", headers=headers, data=body)
        result = response.json()
        return result["access_token"]
    except requests.exceptions.RequestException as e:
        print("Network problem:", e)

def getDestinationApi(city_name):
    access_token = getBearerToken()
    headers = {
        "Authorization": f"Bearer  {access_token}"
    }
    url = f"https://test.api.amadeus.com/v1/reference-data/locations/cities"
    query = {
        "keyword": city_name,
        "max": "2",
        "include": "AIRPORTS",
    }
    response = requests.get(url=url, headers=headers, params=query)
    print(response.json())
    try:
        code = response.json()["data"][0]['iataCode']
    except IndexError:
        print(f"IndexError: No airport code found for {city_name}.")
        return "N/A"
    except KeyError:
        print(f"KeyError: No airport code found for {city_name}.")
        return "Not Found"
    return code


def getFlightDataApi(origin_city_code, destination_city_code, from_time, to_time):
    access_token = getBearerToken()
    headers = {
        "Authorization": f"Bearer  {access_token}"
    }
    url = f"https://test.api.amadeus.com/v2/shopping/flight-offers"
    query = {
            "originLocationCode": origin_city_code,
            "destinationLocationCode": destination_city_code,
            "departureDate": from_time.strftime("%Y-%m-%d"),
            "returnDate": to_time.strftime("%Y-%m-%d"),
            "adults": 1,
            "nonStop": "true",
            "currencyCode": "GBP",
            "max": "10",
    }
    response = requests.get(url=url, headers=headers, params=query)
   
    if response.status_code != 200:
            print(f"check_flights() response code: {response.status_code}")
            print("There was a problem with the flight search.\n"
                  "For details on status codes, check the API documentation:\n"
                  "https://developers.amadeus.com/self-service/category/flights/api-doc/flight-offers-search/api"
                  "-reference")
            print("Response body:", response.text)
            return None

    return response.json()

def sendMessage(message_to_send):
    client = Client(trillo_account_sid, trillo_auth_token)
    message = client.messages.create(
        body= message_to_send,
        from_= trillo_from,
        to= trillo_to,
    )
    print("Message sent successfully\n")


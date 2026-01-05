from api import getData, update_sheety_data_api

class DataManager:
    def __init__(self):
        self.sheet_data = getData()

    def update_sheety_data(self, id, data):
        update_sheety_data_api(id, data)
        

   
        

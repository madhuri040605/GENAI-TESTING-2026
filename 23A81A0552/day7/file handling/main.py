#import req modules
import json

#create the data
test_cases={
    "id":"TC_001",
    "title":"verify login successfully",
    "preconditions":"chrome browser",
    "steps":"open-click-insert-check",
    "excepted":"login success"
}


#store data is json file

with open("test.json","w")  as f:
    json.dump(test_cases,f,indent=2)
print("Data saved Successfully!")


#load the data from  the file
with open("test.json","r") as f:
    loaded_data=json.load(f)

#display all the data
print("ID:",loaded_data["id"])
print("Title:",loaded_data["title"])
# import required modules
import json
# Create Data
test_cases = {
    "id": "TC_001",
    "title" : "Verify the login functionality",
    "preconditions" : "User should be registered",
    "steps" : [
        "Open the application",
        "Enter valid username and password",
        "Click on login button"
    ],
    "priority": "High",
    "expected result": "Login Success Message should be displayed"
    }
# Store data in json file
with open("testcases.json","w") as f:
    json.dump(test_cases,f,indent=" ")
print("Data saved successfully")
#Load the data from the file
with open("testcases.json","r") as f:
    loaded_data=json.load(f);
print(loaded_data)
print("ID : ",loaded_data["id"])
print("Title : ",loaded_data["title"])
print("Steps : ", loaded_data["steps"])

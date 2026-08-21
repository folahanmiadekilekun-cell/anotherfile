# using try and exact, make a fike called data.json,in the process of creating the file 
# show that there is an error in creating the filoe
# then add a json data to the file, 
# if there is an error in the file show there is an error in adding the data


import requests
import json
try:
    file = open("run.json", "w+")
except Exception as e:
    print("There is an error in creating the file:", e)
    try:
     data = {
        "name": "John Doe",
        "age": 30
    }
    except:
       print("there is an error in adding the file")
from pymongo import MongoClient

client=MongoClient("mongodb+srv://folahanmiadekilekun_db_user:kUHzwg5K9WAHqLZM@cluster0.2xt5xt7.mongodb.net/?authSource=admin")
db=client["school"]
classroom=db["classwork"]

# insert a new student document into the "classwork" collection
result = classroom.insert_one({
    "name": "John",
    "age": 20,
    "course": "python programming"
})


print("inserted ID:", result.inserted_id)

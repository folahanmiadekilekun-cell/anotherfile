from pymongo import MongoClient

client=MongoClient("mongodb+srv://folahanmiadekilekun_db_user:kUHzwg5K9WAHqLZM@cluster0.2xt5xt7.mongodb.net/?authSource=admin")
db=client["school"]
students=db["students"]

# insert a new student document into the "students" collection
result = students.insert_one({
    "name": "John Doe",
    "age": 20,
    "course": "python programming"
})


print("inserted ID:", result.inserted_id)
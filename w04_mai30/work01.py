# dictionary
phone_book = {}
phone_book2 = dict()

# สร้างค่าใน dict
student = {
    "name0" : "mama",
    "gender" : "male",
    "age" : "99",
    "tel" : "099-999-9999"
}
#แก้ไขค่า
#student("age") = "30"
#print(student["age"])

#ลบ dict
#del student["age"]
#data_pop = student.pop("age", "no data")
#print(data_pop)

#print(student["name"])
name_student = student.get("name","ไม่มีข้อมูล")
#print(name_student) #ไม่แคช

#room_number, capacity, equipment, teacher,
class_room = {
    "room_number" : "r302",
    "capacity" : 30,
   "equipment" :["computer","projector","microphone"],
   "teacher":{
       "name" : "mama",
       "subject" : "programing",
       "tel" : "099-999-9999"
   }
}
class_room_check = class_room.get("room_number","ไม่มีข้อมูล")
print(class_room_check)
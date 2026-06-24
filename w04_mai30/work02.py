#[]
#f = {
 #   "a" : "dsfdsf"
#}
#t = {"f","d",7}


# set
music_club = {"mama","koko","yoyo","bebe"}
color = {"red","green","blue"}
friut = {"orange","banana","watermelon","givi"}


#print("รายชื่อ",music_club)
print(f"รายชื่อ{music_club}")

#union = รวมกัน
all_member = music_club | color | friut
#print(f"รายชื่อ{all_member}")

#intersection หาสมาชิกร่วม &
color_fruit = color & friut
print(f"รายชื่อ{color_fruit}")

# difference = ส่วนต่าง (-)
dif_color_fruit = friut - color
print(f"รายชื่อ{dif_color_fruit}")

# symmetric difference = อยู่กลุ่มใดกลุ่มหนึ่ง (^)
sym_color_fruit = color ^ friut
print(f"รายชื่อ{sym_color_fruit}")

#การตรวจสอบสมาชิกอยู่ใน set หรือไม่
set_check = {"orange","banana"}
if set_check.issubset(friut):
    print("มี")
else:
    print("ไม่มี")
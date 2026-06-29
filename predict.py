import face_recognition as fr
group = fr.load_image_file("cap.jpg")
img1 = fr.load_image_file("kane.jpg")
img2 = fr.load_image_file("virat.webp")
img3 = fr.load_image_file("jos buttler.png")
img4 = fr.load_image_file("rohit.jpg")
group_locations = fr.face_locations(group)
group_encodings = fr.face_encodings(group)
print("Faces detected:", len(group_locations))
if len(group_locations) == 0:
    print("No faces detected in the group image.")
    exit()

from PIL import Image, ImageDraw
pil_image = Image.fromarray(group)
draw = ImageDraw.Draw(pil_image)

enc1 = fr.face_encodings(img1)[0]
result1 = fr.compare_faces(group_encodings, enc1)
if True in result1:
    print("Kane - Present")
    i = result1.index(True)
    top, right, bottom, left = group_locations[i]
    draw.rectangle((left, top, right, bottom), outline="green", width=3)
else:
    print("Kane - Absent")

enc2 = fr.face_encodings(img2)[0]
result2 = fr.compare_faces(group_encodings, enc2)
if True in result2:
    print("Virat - Present")
    i = result2.index(True)
    top, right, bottom, left = group_locations[i]
    draw.rectangle((left, top, right, bottom), outline="green", width=3)
else:
    print("Virat - Absent")

enc3 = fr.face_encodings(img3)[0]
result3 = fr.compare_faces(group_encodings, enc3)
if True in result3:
    print("Jos Buttler - Present")
    i = result3.index(True)
    top, right, bottom, left = group_locations[i]
    draw.rectangle((left, top, right, bottom), outline="green", width=3)
else:
    print("Jos Buttler - Absent")


enc4 = fr.face_encodings(img4)[0]
result4 = fr.compare_faces(group_encodings, enc4)
if True in result4:
    print("Rohit - Present")
    i = result4.index(True)
    top, right, bottom, left = group_locations[i]
    draw.rectangle((left, top, right, bottom), outline="green", width=3)
else:
    print("Rohit - Absent")


pil_image.show()
pil_image.save("attendance.jpg")
print("Attendance image saved as attendance.jpg")
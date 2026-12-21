f = open('marks.txt' , 'w')

students = {

    101 : {'name' : 'Shahzada Waleed' , 'marks' : 100},
    102 : {'name' : 'Areez' , 'marks' : 90},
    103 : {'name' : 'Ali' , 'marks' : 50},
}

# get valid marks input 
def get_valid_marks():
    while True:
        try:
            marks = float(input("Enter Marks : "))
            return marks
        except ValueError:
            print("Invalid Input! please enter valid marks in Integer...")
# give pass and fail
def get_result(marks):
    if marks >= 25:
        return "pass...\n"
    else:
        return "fail...\n" 

# Number of students are stored 
print("number of students already in the record: ",len(students))

print("\nenter new student detail")
name = input("Enter Student name : ")

rollno = int(input("Enter student roll no :"))
# marks = input("Enter student marks : ")
mark = get_valid_marks()

print('\n')
# add new student and show in title
new_name_title = name.title()
students[rollno] = {'name' : name , 'marks' : mark}
print('Student :' , new_name_title ,"----> Added To the dictionary")

# student 103 marks changed 
if 103 in students:
    students[103]['marks'] = 25

result = get_result(mark)
print("The student is ",result)

print("\n",students)


max = 0
for i in students:
    if students[i]['marks'] > max:
        max = students[i]['marks']

print('\nThe Highest Marks of student is :',max)
print('\n')

average = 0
sum = 0
for i in students:
    sum += students[i]['marks']

average = sum/len(students)
print('\nThe Total OF student marks is :', sum)
print('\n The average of student marks are :', average)

pass_student = 0
for i in students:
    if students[i]['marks'] >= 25:
        pass_student +=1
        print('\nstudent ', students[i],' is passed')
    else:
        print('\nstudent ', students[i],' is failed')

print("\nNumber OF student Pass The Exam :", pass_student)

f.write("\n============== student info ==============\n")
num = 100
for i in students:
    num = i
    f.write(f"\nRoll no : {num}\n")
    f.write(f"name = {students[i]['name']}\n")
    f.write(f"marks = {students[i]['marks']}\n")

f.write('\n\n========= average marks  =========\n')
f.write(f"The Average Marks in class is : {average}")

f.close()

with open('marks.txt') as x:
    content = x.read()
    print(content)
    x.close()
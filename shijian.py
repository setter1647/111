# students = []
# while True:
#     print("\n1.添加学生")
#     print("2.查看学生")
#     print("3.退出")

#     choice = input("请选择:")
#     if choice == "1":
#         name = input("输入名字：")
#         age = input("输入年龄:")
#         students.append({"名字":name,"年龄":age})
#         print(f"添加成功,当前有{len(students)}个学生")
#     elif choice == "2":
#         if len(students) == 0:
#             print("没有添加学生")
#         else:
#             for stu in students:
#                 print(f"名字:{stu['名字']},年龄:{stu['年龄']}")
#     elif choice == "3":
#         print("再见!")
#         break




# students = []
# def add_students():
#     name = input("输入姓名:")
#     age = input("输入年龄:")
#     students.append({"姓名":name,"年龄":age})
#     print("添加成功")
# def show_students():
#     if len(students) == 0:
#         print("没有添加学生")
#     else:
#         for stu in students:
#             print(f"姓名:{stu['姓名']},年龄:{stu['年龄']}")
# while True:
#     print("\n1.添加学生")
#     print("2.查找学生")
#     print("3.退出")
#     choice = input("输入数字:")
#     if choice == "1":
#         add_students()
#     elif choice == "2":
#         show_students()
#     elif choice == "3":
#         print("再见")
#         break












# #练习2：添加学生（10分钟）
# 在上面的基础上，加上 add_student() 函数

# 练习3：查看学生（10分钟）
# 加上 show_students() 函数

# 练习4：删除学生（15分钟）
# 加上 delete_student() 函数

# 思路：输入学号 → 找到对应学生 → 删除

# 练习5：添加验证（10分钟）
# 年龄必须是数字

# 成绩不能超过100
students = []

def add_student():

    while True:
        student_id = input("输入学号:").strip()
        if student_id == "":
            print("输入为空")
            continue
        exists = False
        for stu in students:
            if stu["学号"] == student_id:
                exists = True
                break
        if exists:
            print(f"学号{student_id}重复，重新输入")
            continue
        else:
            break

    while True:
        student_name = input("输入姓名").strip()
        if student_name == "":
            print("姓名不能为空")
            continue
        else:
            break

    while True:
        try:
            age = int(input("输入年龄:").strip())
            if age <=0 or age >120:
                print("请输入正确年龄")
                continue
            else:
                print(f"年龄{age}验证通过")
                break
        except ValueError:
            print("请输入有效整数")  
    students.append({"学号":student_id,"姓名":student_name,"年龄":age})
    print(f"成功添加学生{student_name}")

def show_students():
    if len(students) == 0:
        print("没有添加学生")
    else:
        for stu in students:
            print(f"学号：{stu['学号']},姓名:{stu['姓名']},年龄:{stu['年龄']}")

def delete_student():
    student_id = input("输入要删除的学号:").strip()
    for i in range(len(students)):
        if students[i]["学号"] == student_id:
            del students[i]
            print(f"成功删除{student_id}号学生")
            return
    print(f"未找到{student_id}号学生")

def main():
    while True:
        print("1.添加学生\n2.查看所有学生\n3.删除学生\n4.退出")
        choice = input("选择:")
        if choice == "1":
            add_student()
        elif choice == "2":
            show_students()
        elif choice == "3":
            delete_student()
        elif choice == "4":
            print("再见")
            break
        else:
            print("输入无效")
            
main()






# students = [
#     {"姓名": "张三", "年龄": 18},
#     {"姓名": "李四", "年龄": 19},
#     {"姓名": "王五", "年龄": 20}
# ]
# def delete_student():
#     name = input("输入删除的姓名:")
#     for stu in students:
#         if stu["姓名"] == name:
#             students.remove(stu)
#             print("删除成功")
#             return
#     print(f"输入无效{name}")
# delete_student()
# print(students)






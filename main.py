from student_manager import StudentManager


def main():
    manager = StudentManager()
    manager.load_data()

    while True:
        print("\n" + "=" * 40)
        print("       学生信息管理系统")
        print("=" * 40)
        print("  1. 添加学生")
        print("  2. 删除学生")
        print("  3. 修改学生")
        print("  4. 查询学生")
        print("  5. 显示全部")
        print("  0. 退出系统")
        print("=" * 40)

        choice = input("请输入操作编号: ").strip()

        if choice == "1":
            name = input("请输入姓名: ").strip()
            age = input("请输入年龄: ").strip()
            student_id = input("请输入学号: ").strip()
            if manager.add_student(name, age, student_id):
                print("[OK] 添加成功！")
            else:
                print("[!] 学号已存在，添加失败！")

        elif choice == "2":
            student_id = input("请输入要删除的学生学号: ").strip()
            if manager.delete_student(student_id):
                print("[OK] 删除成功！")
            else:
                print("[!] 未找到该学号的学生！")

        elif choice == "3":
            student_id = input("请输入要修改的学生学号: ").strip()
            student = manager.get_student(student_id)
            if student:
                print(f"当前信息: 姓名={student['name']}, 年龄={student['age']}")
                name = input("请输入新姓名（直接回车跳过）: ").strip()
                age = input("请输入新年龄（直接回车跳过）: ").strip()
                if manager.update_student(student_id, name, age):
                    print("[OK] 修改成功！")
                else:
                    print("[!] 修改失败！")
            else:
                print("[!] 未找到该学号的学生！")

        elif choice == "4":
            keyword = input("请输入查询关键字（姓名或学号）: ").strip()
            results = manager.search_student(keyword)
            if results:
                print(f"\n找到 {len(results)} 条记录:")
                for s in results:
                    print(f"  学号: {s['id']}, 姓名: {s['name']}, 年龄: {s['age']}")
            else:
                print("[!] 未找到匹配的学生！")

        elif choice == "5":
            students = manager.get_all_students()
            if students:
                print(f"\n共 {len(students)} 名学生:")
                for s in students:
                    print(f"  学号: {s['id']}, 姓名: {s['name']}, 年龄: {s['age']}")
            else:
                print("暂无学生数据。")

        elif choice == "0":
            manager.save_data()
            print("感谢使用，再见！")
            break

        else:
            print("[!] 无效输入，请重新选择。")


if __name__ == "__main__":
    main()

"""学生信息管理系统 - 核心业务逻辑模块"""

import json
import os
from typing import Optional


class StudentManager:
    """学生信息管理器，负责增删改查及数据持久化"""

    DATA_FILE = "students.json"

    def __init__(self):
        self.students: list[dict] = []

    def load_data(self) -> None:
        """从 JSON 文件加载数据"""
        if os.path.exists(self.DATA_FILE):
            try:
                with open(self.DATA_FILE, "r", encoding="utf-8") as f:
                    self.students = json.load(f)
            except (json.JSONDecodeError, IOError):
                self.students = []

    def save_data(self) -> None:
        """将数据保存到 JSON 文件"""
        with open(self.DATA_FILE, "w", encoding="utf-8") as f:
            json.dump(self.students, f, ensure_ascii=False, indent=2)

    def add_student(self, name: str, age: str, student_id: str) -> bool:
        """添加学生，学号不能重复"""
        if any(s["id"] == student_id for s in self.students):
            return False
        self.students.append({"id": student_id, "name": name, "age": age})
        return True

    def delete_student(self, student_id: str) -> bool:
        """根据学号删除学生"""
        for i, s in enumerate(self.students):
            if s["id"] == student_id:
                self.students.pop(i)
                return True
        return False

    def update_student(self, student_id: str, name: Optional[str], age: Optional[str]) -> bool:
        """更新学生信息，空值表示不修改"""
        for s in self.students:
            if s["id"] == student_id:
                if name:
                    s["name"] = name
                if age:
                    s["age"] = age
                return True
        return False

    def get_student(self, student_id: str) -> Optional[dict]:
        """根据学号获取单个学生信息"""
        for s in self.students:
            if s["id"] == student_id:
                return s
        return None

    def search_student(self, keyword: str) -> list[dict]:
        """根据姓名或学号关键字模糊查询"""
        return [s for s in self.students if keyword in s["name"] or keyword in s["id"]]

    def get_all_students(self) -> list[dict]:
        """获取所有学生"""
        return self.students

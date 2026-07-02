from fastapi import FastAPI
from pydantic import BaseModel
from typing import Optional
class AddCourse(BaseModel):
    id:int
    code:str
    name:str
    duration:float
    fee:float

class UpdateCourses(BaseModel):
    code:str
    name:str
    duration:float
    fee:float

app = FastAPI()

courses = [
    {"id": 1, "code": "PY101", "name": "Python Basic", "duration": 30, "fee": 3000000},
    {"id": 2, "code": "API101", "name": "FastAPI Basic", "duration": 24, "fee": 2500000},
    {"id": 3, "code": "JV101", "name": "Java Basic", "duration": 40, "fee": 4000000}
]

@app.get('/courses')
def seach_and_filter(keyword: Optional[str] = None, min_fee: Optional[float] = None, max_fee: Optional[float] = None):
    result = courses.copy()
    if keyword:
        result = [course for course in result if keyword.lower() in course["code"].lower() or keyword.lower() in course["name"].lower()]
    if min_fee is not None:
        result = [course for course in result if course["fee"] >= min_fee]
    if max_fee is not None:
        result = [course for course in result if course["fee"] <= max_fee]
    if not result:
        return {
            "message": "Khong tim thay khoa hoc",
            "data":None
        }

    return {
        "message": "Lay danh sach khoa hoc thanh cong",
        "total": len(result),
        "data": result
    }


@app.get('/courses/{course_id}')
def get_course_by_id(course_id:int):
    result = [course for course in courses if course["id"] == course_id]
    if not result:
        return {
            "message": "Khong tim thay khoa hoc",
            "data":None
        }
    return {
            "message": f"Tim thay khoa hoc co id {course_id}",
            "data":result
        }

@app.put('/courses/{course_id}')
def update_course(course_id:int, new_course:UpdateCourses):
    for course in courses:
        if course["id"] == course_id:
            course["code"] = new_course.code
            course["name"] = new_course.name
            course["duration"] = new_course.duration
            course["fee"] = new_course.fee
            return{
                "message":f"Cap nhat thanh cong khoa hoc co id {course_id}",
                "data":course
            }
    return{
        "message":f"Khong tim thay khoa hoc",
        "data":None
    }

@app.delete('/courses/{course_id}')
def delete_course(course_id:int):
    for course in courses:
        if course["id"] == course_id:
            courses.remove(course)
            return{
                "message":f"Xoa thanh cong khoa hoc co id {course_id}",
                "data":course
            }
    return{
        "message":f"Khong tim thay khoa hoc",
        "data":None
    }

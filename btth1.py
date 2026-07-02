from fastapi import FastAPI
from pydantic import BaseModel, Field
from typing import Optional

app = FastAPI()

class CourseCreateSchema(BaseModel):
    id: int
    code: str
    name: str = Field(..., min_length=1)
    duration: float = Field(..., gt=0)
    fee: float = Field(..., ge=0)

class CourseUpdateSchema(BaseModel):
    code: str
    name: str = Field(..., min_length=1)
    duration: float = Field(..., gt=0)
    fee: float = Field(..., ge=0)

course_list = [
    {"id": 1, "code": "PY101", "name": "Python Basic", "duration": 30.0, "fee": 3000000.0},
    {"id": 2, "code": "API101", "name": "FastAPI Basic", "duration": 24.0, "fee": 2500000.0},
    {"id": 3, "code": "JV101", "name": "Java Basic", "duration": 40.0, "fee": 4000000.0}
]

@app.get('/courses')
def get_and_filter_courses(
    keyword: Optional[str] = None,
    min_fee: Optional[float] = None,
    max_fee: Optional[float] = None
):
    filtered_result = course_list.copy()
    
    if keyword:
        lower_keyword = keyword.lower()
        filtered_result = [
            course for course in filtered_result 
            if lower_keyword in course["name"].lower() or lower_keyword in course["code"].lower()
        ]
        
    if min_fee is not None:
        filtered_result = [course for course in filtered_result if course["fee"] >= min_fee]
        
    if max_fee is not None:
        filtered_result = [course for course in filtered_result if course["fee"] <= max_fee]
        
    return {
        "message": "Lay danh sach khoa hoc thanh cong",
        "total": len(filtered_result),
        "data": filtered_result
    }

@app.get('/courses/{search_id}')
def get_course_detail(search_id: int):
    for course in course_list:
        if course["id"] == search_id:
            return {
                "message": f"Tim thay khoa hoc co id {search_id}",
                "data": course
            }
    return {
        "message": "Course not found",
        "data": None
    }

@app.post('/courses')
def create_new_course(input_data: CourseCreateSchema):
    for course in course_list:
        if course["id"] == input_data.id:
            return {
                "message": "ID da ton tai",
                "data": None
            }
            
    for course in course_list:
        if course["code"].lower() == input_data.code.lower():
            return {
                "message": "Code khoa hoc da ton tai",
                "data": None
            }
            
    new_course = {
        "id": input_data.id,
        "code": input_data.code.upper(),
        "name": input_data.name,
        "duration": input_data.duration,
        "fee": input_data.fee
    }
    course_list.append(new_course)
    return {
        "message": "Them moi thanh cong",
        "data": new_course
    }

@app.put('/courses/{update_id}')
def update_existing_course(update_id: int, new_data: CourseUpdateSchema):
    target_course = None
    for course in course_list:
        if course["id"] == update_id:
            target_course = course
            break
            
    if target_course is None:
        return {
            "message": "Course not found",
            "data": None
        }
        
    for course in course_list:
        if course["code"].lower() == new_data.code.lower() and course["id"] != update_id:
            return {
                "message": "Code khoa hoc da ton tai o khoa hoc khac",
                "data": None
            }
            
    target_course["code"] = new_data.code.upper()
    target_course["name"] = new_data.name
    target_course["duration"] = new_data.duration
    target_course["fee"] = new_data.fee
    
    return {
        "message": f"Cap nhat thanh cong khoa hoc co id {update_id}",
        "data": target_course
    }

@app.delete('/courses/{delete_id}')
def delete_existing_course(delete_id: int):
    for course in course_list:
        if course["id"] == delete_id:
            course_list.remove(course)
            return {
                "message": f"Xoa thanh cong khoa hoc co id {delete_id}",
                "data": course
            }
    return {
        "message": "Course not found",
        "data": None
    }

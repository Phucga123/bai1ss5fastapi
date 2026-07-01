from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(
    title="Course Management API"
)

courses = [
    {
        "id": 1,
        "code": "PY101",
        "name": "Python Basic",
        "duration": 30,
        "fee": 3000000
    },
    {
        "id": 2,
        "code": "API101",
        "name": "FastAPI Basic",
        "duration": 24,
        "fee": 2500000
    },
    {
        "id": 3,
        "code": "JV101",
        "name": "Java Basic",
        "duration": 40,
        "fee": 4000000
    }
]


class Course(BaseModel):
    code: str
    name: str
    duration: int
    fee: int


@app.post("/courses")
def create_course(course: Course):

    new_id = len(courses) + 1

    new_course = {
        "id": new_id,
        **course.dict()
    }

    courses.append(new_course)

    return new_course


@app.get("/courses")
def get_courses(
    keyword: str = None,
    min_fee: int = None,
    max_fee: int = None
):

    result = courses

    if keyword:
        result = [
            c for c in result
            if keyword.lower() in c["name"].lower()
            or keyword.lower() in c["code"].lower()
        ]

    if min_fee:
        result = [
            c for c in result
            if c["fee"] >= min_fee
        ]

    if max_fee:
        result = [
            c for c in result
            if c["fee"] <= max_fee
        ]

    return result


@app.get("/courses/{course_id}")
def get_course(course_id: int):

    for course in courses:
        if course["id"] == course_id:
            return course

    raise HTTPException(
        status_code=404,
        detail="Course not found"
    )


@app.put("/courses/{course_id}")
def update_course(
    course_id: int,
    course_update: Course
):

    for course in courses:

        if course["id"] == course_id:

            course["code"] = course_update.code
            course["name"] = course_update.name
            course["duration"] = course_update.duration
            course["fee"] = course_update.fee

            return course

    raise HTTPException(
        status_code=404,
        detail="Course not found"
    )


@app.delete("/courses/{course_id}")
def delete_course(course_id: int):

    for index, course in enumerate(courses):

        if course["id"] == course_id:

            deleted = courses.pop(index)

            return {
                "message": "Deleted successfully",
                "course": deleted
            }

    raise HTTPException(
        status_code=404,
        detail="Course not found"
    )
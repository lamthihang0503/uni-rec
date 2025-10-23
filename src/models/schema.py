from pydantic import BaseModel
from typing import Optional

class CourseRecommendation(BaseModel):
    courseID: str
    courseName: str
    semester: Optional[str] = None  # Một số gợi ý có thể không có học kỳ cụ thể
    reason: Optional[str] = None    # Lý do gợi ý (ví dụ: "Cần học lại do điểm F")
    gradeValue: Optional[str] = None

    class Config:
        orm_mode = True
# file: src/api/recommendations.py

from fastapi import APIRouter
from typing import List

# Import các hàm xử lý logic từ gói services
from src.services import recom_comp, recom_opt, recom_retake, recom_pres
# Import schema
from src.models.schema import CourseRecommendation

# Tạo một router, tiền tố và tag sẽ giúp gom nhóm các API này trong trang docs
router = APIRouter(
    prefix="/recommendations",
    tags=["Recommendations"]
)

@router.get("/compulsory/{student_id}", response_model=List[CourseRecommendation])
def get_compulsory(student_id: str):
    """Gợi ý các khóa học bắt buộc mà sinh viên chưa học."""
    return recom_comp.recommend_compulsory_courses(student_id)

@router.get("/optional/{student_id}", response_model=List[CourseRecommendation])
def get_optional(student_id: str):
    """Gợi ý các khóa học tự chọn phù hợp."""
    return recom_opt.recommend_optional_courses(student_id)

@router.get("/next/{course_id}", response_model=List[CourseRecommendation])
def get_nexts(student_id: str):
    """Liệt kê các khóa học tiếp theo của một sinh viên."""
    return recom_pres.recommend_next_courses(student_id)

@router.get("/retake/{student_id}", response_model=List[CourseRecommendation])
def get_retake(student_id: str):
    """Gợi ý các khóa học cần học lại."""
    return recom_retake.recommend_retake_courses(student_id)

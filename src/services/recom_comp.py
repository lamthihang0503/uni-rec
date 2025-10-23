from src.ontology.sparkql import load_graph, recommend_compulsory_courses_query
from fastapi import APIRouter

def recommend_compulsory_courses(student_id: str = None):
    g = load_graph()
    query = recommend_compulsory_courses_query
    results = g.query(query)
    recommendations = []
    for row in results:
        sid = str(row.studentID)
        print("Test")
        if student_id is None or sid == student_id:
            recommendations.append({
                "studentID": sid,
                "studentName": str(row.studentName),
                "courseID": str(row.courseID),
                "courseName": str(row.courseName),
                "semester": str(row.semester),
                "requirementType": str(row.reqTypeLabel)
            })
    return recommendations

if __name__ == "__main__":
    student_id = "2349539"
    print(f"=== Optional Courses Recommended for {student_id} ===")
    for c in recommend_compulsory_courses(student_id):
        print(f"{c['courseID']} | {c['courseName']} | Semester: {c['semester']}")



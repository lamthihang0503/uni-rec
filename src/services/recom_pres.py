from src.ontology.sparkql import load_graph, recommend_next_courses_query

def recommend_next_courses(student_id: str = None):
    g = load_graph()
    query = recommend_next_courses_query
    results = g.query(query)
    recommendations = []
    for row in results:
        sid = str(row.studentID)
        if student_id is None or sid == student_id:
            recommendations.append({
                "studentID": sid,
                "studentName": str(row.studentName),
                "passedCourseID": str(row.passedCourse).split("#")[-1],
                "passedCourseName": str(row.passedCourseName),
                "courseID": str(row.targetCourse).split("#")[-1],
                "courseName": str(row.targetCourseName)
            })
    return recommendations

if __name__ == "__main__":
    student_id = "2349539"

    print(f"=== Presequite Courses Recommended for {student_id} ===")
    for c in recommend_next_courses(student_id):
        print(f"{c['courseID']} | {c['courseName']}")

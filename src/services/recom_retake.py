from src.ontology.sparkql import load_graph, recommend_retake_courses_query

def recommend_retake_courses(student_id: str = None):
    g = load_graph()
    query = recommend_retake_courses_query
    results = g.query(query)
    retake_list = []
    for row in results:
        sid = str(row.studentID)
        if student_id is None or sid == student_id:
            retake_list.append({
                "studentID": sid,
                "studentName": str(row.studentName),
                "courseID": str(row.courseID),
                "courseName": str(row.courseName),
                "gradeValue": str(row.gradeValue)
            })
    return retake_list

if __name__ == '__main__':
    result = recommend_retake_courses("2349539")
    for c in result:
        print(c['courseName'], c['gradeValue'])


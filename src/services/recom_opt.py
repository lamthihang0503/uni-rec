from src.ontology.sparkql import load_graph, get_earned_credits_by_group_query, recommend_optional_courses_query

def get_earned_credits_by_group(g):
    query = get_earned_credits_by_group_query
    results = g.query(query)
    earned_credits = {}
    for row in results:
        print("Test")
        student_id = str(row.studentID)
        group_uri = str(row.groupURI)
        credits = int(row.earnedCredits)
        if student_id not in earned_credits:
            earned_credits[student_id] = {}
        earned_credits[student_id][group_uri] = credits
    
    return earned_credits


def recommend_optional_courses(student_id: str = None):
    g = load_graph()
    earned_credits_map = get_earned_credits_by_group(g)
    query = recommend_optional_courses_query
    results = g.query(query)
    print(f"Total query results: {len(results)}")
    recommendations = []
    for row in results:
        sid = str(row.studentID)
        group_uri = str(row.groupURI)
        min_credits = int(row.minCredits)
        earned = earned_credits_map.get(sid, {}).get(group_uri, 0)
        if earned < min_credits:
            if student_id is None or sid == student_id:
                recommendations.append({
                    "studentID": sid,
                    "studentName": str(row.studentName),
                    "courseID": str(row.courseID),
                    "courseName": str(row.courseName),
                    "semester": str(row.semester),
                    "optionalGroup": str(row.optionalGroupName),
                    "earnedCredits": earned,
                    "minCredits": min_credits
                })
    return recommendations


if __name__ == "__main__":
    student_id = "2349539"

    print(f"=== Optional Courses Recommended for Student {student_id} ===")
    recommendations = recommend_optional_courses(student_id)
    
    if recommendations:
        for c in recommendations:
            print(f"{c['courseID']} | {c['courseName']} | Semester: {c['semester']}")
            print(f"  Group: {c['optionalGroup']} | Credits: {c['earnedCredits']}/{c['minCredits']}")
            print()
    else:
        print("No recommendations found or student has completed all requirements.")
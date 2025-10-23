from rdflib import Graph
from config import ONTOLYGY_PATH, DATA_PATH

def load_graph():
    g = Graph()
    g.parse(ONTOLYGY_PATH.as_uri(), format="xml")
    g.parse(DATA_PATH.as_uri(), format="turtle")
    return g

PREFIX = """
PREFIX rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#>
PREFIX xsd: <http://www.w3.org/2001/XMLSchema#>
PREFIX uni: <http://www.semanticweb.org/admin/ontologies/2025/4/university-ontology-31#>
"""

recommend_compulsory_courses_query = PREFIX + """
    SELECT DISTINCT ?studentID ?studentName ?courseID ?courseName ?semester ?reqTypeLabel
    WHERE {
      ?student a uni:Student ;
               uni:studentID ?studentID ;
               uni:studentFullName ?studentName.

      ?pcl uni:linksProgram uni:TrainingProgram_TP2023 ;
           uni:linksCourse ?course ;
           uni:requirementType ?reqType ;
           uni:stipulatedSemester ?semester .

      FILTER(xsd:integer(?reqType) = 0)     # 0 = Compulsory

      ?course uni:courseID ?courseID ;
              uni:courseName ?courseName .

      FILTER NOT EXISTS {
         ?student uni:hasAchievedGrade ?grade .
         ?grade uni:forCourse ?course .
      }

      BIND(
        IF(xsd:integer(?reqType) = 0, "Compulsory", "Optional") 
        AS ?reqTypeLabel
      )
    }
    ORDER BY ?studentID ?semester
    """

get_earned_credits_by_group_query = PREFIX + """
    SELECT ?studentID ?groupURI (SUM(xsd:integer(?credit)) AS ?earnedCredits)
    WHERE {
        ?student a uni:Student ;
                 uni:studentID ?studentID ;
                 uni:hasAchievedGrade ?grade .
        
        ?grade uni:forCourse ?courseTaken .
        
        ?pcl uni:linksCourse ?courseTaken ;
             uni:partOfOptionalGroup ?groupURI .
        
        ?courseTaken uni:credits ?credit .
    }
    GROUP BY ?studentID ?groupURI
    """

recommend_optional_courses_query = PREFIX + """
    SELECT DISTINCT ?studentID ?studentName ?courseID ?courseName ?semester 
                    ?optionalGroupName ?minCredits ?groupURI
    WHERE {
        ?student a uni:Student ;
                 uni:studentID ?studentID ;
                 uni:studentFullName ?studentName .

        ?group a uni:OptionalGroup;
               uni:minCreditsRequired ?minCredits ;
               uni:optionalGroupDescription ?optionalGroupName .

        ?pcl uni:linksProgram uni:TrainingProgram_TP2023 ;
             uni:linksCourse ?course ;
             uni:requirementType ?reqType ;
             uni:partOfOptionalGroup ?group ;
             uni:stipulatedSemester ?semester .
        
        BIND(?group AS ?groupURI)
        
        FILTER(xsd:integer(?reqType) = 1)
        
        ?course uni:courseID ?courseID ;
                uni:courseName ?courseName ;
                uni:credits ?courseCredits .
        
        # Sinh viên chưa hoàn thành môn này
        FILTER NOT EXISTS {
            ?student uni:hasAchievedGrade ?grade2 .
            ?grade2 uni:forCourse ?course .
        }
    }
    """

recommend_next_courses_query = PREFIX + """
    SELECT DISTINCT 
        ?student ?studentID ?studentName 
        ?passedCourse ?passedCourseName 
        ?targetCourse ?targetCourseName
    WHERE {
        ?student rdf:type uni:Student .
        OPTIONAL { ?student uni:studentID ?studentID. }
        OPTIONAL { ?student uni:studentFullName ?studentName. }

        ?grade rdf:type uni:Grade ;
               uni:achievedByStudent ?student ;
               uni:forCourse ?passedCourse ;
               uni:gradeResult ?gradeResult .
        FILTER(STR(?gradeResult) != "F" && STR(?gradeResult) != "f")

        OPTIONAL { ?passedCourse uni:courseName ?passedCourseName. }

        ?targetCourse uni:hasPrerequisite ?passedCourse .
        OPTIONAL { ?targetCourse uni:courseName ?targetCourseName. }

        FILTER NOT EXISTS {
            ?g2 rdf:type uni:Grade ;
                uni:achievedByStudent ?student ;
                uni:forCourse ?targetCourse .
        }
    }
    ORDER BY ?studentID ?targetCourseName
    """

recommend_retake_courses_query = PREFIX + """
    SELECT ?studentID ?studentName ?courseID ?courseName ?gradeValue
    WHERE {
      ?grade a uni:Grade ;
             uni:gradeResult ?gradeValue ;
             uni:achievedByStudent ?student ;
             uni:forCourse ?course .
      FILTER(?gradeValue IN ("D+", "D", "F"))

      ?student uni:studentID ?studentID ;
               uni:studentFullName ?studentName .

      ?course  uni:courseID  ?courseID ;
               uni:courseName ?courseName .
    }
    ORDER BY ?studentID ?courseID
    """

if __name__ == '__main__':
    print(load_graph())
    pass
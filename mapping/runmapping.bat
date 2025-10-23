@echo off
java -jar rmlmapper-8.0.0-r378-all.jar ^
  -m university-ontology-31-mapping.ttl ^
  -o university-datafake-31-mapping-output.ttl ^
  -dsn jdbc:mysql://localhost:3306/tp_db_fake?useSSL=false ^
  -u root ^
  -p M!nh!s12004
pause

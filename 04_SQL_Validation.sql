Student Management System
SQL Validation Queries

Verify Student Created
SELECT * FROM Students
WHERE StudentID = 101;

Verify Student Details
SELECT StudentID,
       StudentName,
       Email,
       Course
FROM Students
WHERE StudentID = 101;

Verify Student Updated
SELECT *
FROM Students
WHERE StudentID = 101;

Verify Student Deleted
SELECT *
FROM Students
WHERE StudentID = 101;

Verify Duplicate Student IDs
SELECT StudentID,
       COUNT(*)
FROM Students
GROUP BY StudentID
HAVING COUNT(*) > 1;

Verify Active Students
SELECT *
FROM Students
WHERE Status='Active';

Verify Attendance
SELECT *
FROM Attendance
WHERE StudentID=101;

Verify Student Results
SELECT *
FROM Results
WHERE StudentID=101;

Verify Course Details
SELECT *
FROM Courses;

Verify Total Students
SELECT COUNT(*)
FROM Students;
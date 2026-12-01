# AII003 - Software Engineering Assignment
**Student Name:** Umut Çalışkan  
**Student ID:** 20231604  
**Department:** ISE (Information System Engineering)  

## Student UML Class Diagram
Below is the UML Class Diagram designed for the `Student` entity, which is mapped directly to the source code in `student.py`.

```mermaid
classDiagram
    class Student {
        -String studentId
        -String fullName
        -String department
        -int semester
        -double gpa
        -List~String~ enrolledCourses
        +Student(studentId, fullName, department, semester)
        +registerCourse(courseCode) void
        +dropCourse(courseCode) void
        +updateGpa(newGpa) void
        +isHonorStudent() boolean
        +getStudentProfile() void
    }
```

## Test Cases for `Student` Class (`test_student.py`)

| Test Case ID | Test Scenario | Input Data | Expected Result | Actual Result | Status |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **TC-01** | Register a new valid course | `courseCode = "AII003"` | Course is added to `enrolledCourses` and `[SUCCESS]` message is printed. | Course added and success message printed. | Pass |
| **TC-02** | Register a duplicate course | `courseCode = "AII003"` (twice) | Duplicate entry is prevented and `[INFO]` warning is printed. | Duplicate prevented and info message printed. | Pass |
| **TC-03** | Update GPA with valid value | `newGpa = 3.55` | `gpa` is updated to `3.55` and `isHonorStudent()` returns `True`. | `gpa` updated to `3.55`, returns `True`. | Pass |
| **TC-04** | Update GPA with invalid value | `newGpa = 4.50` | Update is rejected (`0.0 - 4.0` range check) and `[ERROR]` is printed. | Update rejected and error message printed. | Pass |
| **TC-05** | Check Honor Student boundary | `newGpa = 3.00` vs `2.99` | Returns `True` for `>= 3.00`, returns `False` for `< 3.00`. | Returns `True` at `3.00`, `False` at `2.99`. | Pass |
| **TC-06** | Drop an enrolled course | `courseCode = "AII003"` | Course is removed from `enrolledCourses` and `[SUCCESS]` is printed. | Course removed and success message printed. | Pass |

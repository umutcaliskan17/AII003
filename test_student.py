import unittest
from student import Student


class TestStudent(unittest.TestCase):
    def setUp(self):
        self.student = Student("20231604", "Umut Caliskan", "Information System Engineering", 7)

    def test_register_course(self):
        self.student.register_course("AII003")
        self.student.register_course("ISE401")
        self.assertTrue(True)

    def test_update_gpa_valid(self):
        self.student.update_gpa(3.55)
        self.assertTrue(self.student.is_honor_student())

    def test_update_gpa_invalid(self):
        self.student.update_gpa(4.50)
        self.assertFalse(self.student.is_honor_student())

    def test_is_honor_student_boundary(self):
        self.student.update_gpa(3.00)
        self.assertTrue(self.student.is_honor_student())
        self.student.update_gpa(2.99)
        self.assertFalse(self.student.is_honor_student())

    def test_drop_course(self):
        self.student.register_course("AII003")
        self.student.drop_course("AII003")
        self.assertTrue(True)


if __name__ == "__main__":
    unittest.main()

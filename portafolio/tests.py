from django.test import TestCase
from .models import Student

class BasicTest(TestCase):
    def test_student_str(self):
        s = Student.objects.create(name="Test", slug="test")
        self.assertEqual(str(s), "Test")

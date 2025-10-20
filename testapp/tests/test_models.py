from django.test import TestCase
from django.core.exceptions import ValidationError
from django.contrib.auth.models import User
from testapp.models import Calculation

class ModelTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )

    def test_calculation_model_creation(self):
        """Test creating a Calculation model instance."""
        calculation = Calculation.objects.create(
            num1=10.5,
            num2=5.2,
            operation='+',
            result=15.7
        )
        self.assertEqual(calculation.num1, 10.5)
        self.assertEqual(calculation.num2, 5.2)
        self.assertEqual(calculation.operation, '+')
        self.assertEqual(calculation.result, 15.7)

    def test_calculation_model_str(self):
        """Test the __str__ method of the Calculation model."""
        calculation = Calculation.objects.create(
            num1=8.0,
            num2=2.0,
            operation='/',
            result=4.0
        )
        self.assertEqual(str(calculation), "8.0 / 2.0 = 4.0")
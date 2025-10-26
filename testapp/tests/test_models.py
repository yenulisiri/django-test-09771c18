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
            operation='+',
            num1=10.5,
            num2=5.2,
            result=15.7
        )
        self.assertEqual(calculation.operation, '+')
        self.assertEqual(calculation.num1, 10.5)
        self.assertEqual(calculation.num2, 5.2)
        self.assertEqual(calculation.result, 15.7)

    def test_calculation_model_str_representation(self):
        """Test the __str__ method of the Calculation model."""
        calculation = Calculation.objects.create(
            operation='-',
            num1=20.0,
            num2=8.0,
            result=12.0
        )
        self.assertEqual(str(calculation), "-: 20.0 - 8.0 = 12.0")
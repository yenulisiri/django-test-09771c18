from django.test import TestCase
from rest_framework.exceptions import ValidationError
from django.contrib.auth.models import User
from testapp.models import Calculation
from testapp.serializers import CalculationSerializer


class SerializerTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )

    def test_calculation_serializer_valid_data(self):
        """Test serializer with valid data."""
        data = {
            'operation': '+',
            'num1': 5.0,
            'num2': 3.0,
            'result': 8.0
        }
        serializer = CalculationSerializer(data=data)
        self.assertTrue(serializer.is_valid())
        self.assertEqual(serializer.validated_data, data)

    def test_calculation_serializer_invalid_data_divide_by_zero(self):
        """Test serializer with invalid data (divide by zero)."""
        data = {
            'operation': '/',
            'num1': 10.0,
            'num2': 0.0,
            'result': 0.0  # Result is irrelevant for validation
        }
        serializer = CalculationSerializer(data=data)
        self.assertFalse(serializer.is_valid())
        self.assertEqual(len(serializer.errors), 1)
        self.assertIn('non_field_errors', serializer.errors)
        self.assertEqual(serializer.errors['non_field_errors'][0], 'Cannot divide by zero.')

    def test_calculation_serializer_create(self):
        """Test serializer's create method with valid data."""
        data = {
            'operation': '+',
            'num1': 5.0,
            'num2': 3.0,
            'result': 8.0
        }
        serializer = CalculationSerializer(data=data)
        serializer.is_valid(raise_exception=True)
        calculation = serializer.create(serializer.validated_data)
        self.assertEqual(calculation.operation, '+')
        self.assertEqual(calculation.num1, 5.0)
        self.assertEqual(calculation.num2, 3.0)
        self.assertEqual(calculation.result, 8.0)
        self.assertIsNotNone(calculation.pk)  # Ensure it's saved in the db

    def test_calculation_serializer_update(self):
        """Test serializer's update method."""
        calculation = Calculation.objects.create(
            operation='-',
            num1=10.0,
            num2=2.0,
            result=8.0
        )
        data = {
            'operation': '*',
            'num1': 10.0,
            'num2': 2.0,
            'result': 20.0
        }
        serializer = CalculationSerializer(calculation, data=data)
        serializer.is_valid(raise_exception=True)
        updated_calculation = serializer.update(calculation, serializer.validated_data)
        self.assertEqual(updated_calculation.operation, '*')
        self.assertEqual(updated_calculation.num1, 10.0)
        self.assertEqual(updated_calculation.num2, 2.0)
        self.assertEqual(updated_calculation.result, 20.0)
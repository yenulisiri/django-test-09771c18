from django.test import TestCase
from rest_framework.test import APITestCase, APIClient
from rest_framework import status
from django.urls import reverse
from django.contrib.auth.models import User
from testapp.models import Calculation


class ViewTests(APITestCase):
    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
        self.calculator_url = reverse('calculator')

    def test_calculator_api_post_addition_positive(self):
        """FR-001 - P-ADD-001: Successfully add two positive floating-point numbers"""
        data = {'operation': '+', 'num1': 15.3, 'num2': 20.7}
        response = self.client.post(self.calculator_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn('result', response.data)
        self.assertEqual(response.data['result'], 36.0)

    def test_calculator_api_post_addition_negative_and_zero(self):
        """FR-001 - P-ADD-002: Correctly add floating-point numbers including negative and zero"""
        data = {'operation': '+', 'num1': -5.5, 'num2': 0.0}
        response = self.client.post(self.calculator_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn('result', response.data)
        self.assertEqual(response.data['result'], -5.5)

    def test_calculator_api_post_addition_reject_non_numeric(self):
         """FR-001 - N-ADD-001: Reject non-numeric operand input"""
         data = {'operation': '+', 'num1': 10.0, 'num2': 'invalid_string'}
         response = self.client.post(self.calculator_url, data, format='json')
         self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
         self.assertIn('num2', response.data)

    def test_calculator_api_post_addition_reject_missing_operand(self):
        """FR-001 - N-ADD-002: Reject request with missing required operand"""
        data = {'operation': '+', 'num1': 25.0}
        response = self.client.post(self.calculator_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('num2', response.data)

    def test_calculator_api_post_subtraction_positive(self):
        """FR-002-POS-001: Perform basic positive floating-point subtraction"""
        data = {'operation': '-', 'num1': 7.5, 'num2': 2.3}
        response = self.client.post(self.calculator_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn('result', response.data)
        self.assertEqual(response.data['result'], 5.2)

    def test_calculator_api_post_subtraction_negative_and_zero(self):
        """FR-002-POS-002: Handle subtraction involving negative floats and zero"""
        data1 = {'operation': '-', 'num1': -10.5, 'num2': 2.5}
        response1 = self.client.post(self.calculator_url, data1, format='json')
        self.assertEqual(response1.status_code, status.HTTP_200_OK)
        self.assertIn('result', response1.data)
        self.assertEqual(response1.data['result'], -13.0)

        data2 = {'operation': '-', 'num1': 5.0, 'num2': 0.0}
        response2 = self.client.post(self.calculator_url, data2, format='json')
        self.assertEqual(response2.status_code, status.HTTP_200_OK)
        self.assertIn('result', response2.data)
        self.assertEqual(response2.data['result'], 5.0)

    def test_calculator_api_post_subtraction_reject_non_numeric(self):
        """FR-002-NEG-001: Reject non-numeric input for operands"""
        data = {'operation': '-', 'num1': 'invalid_text', 'num2': 2.5}
        response = self.client.post(self.calculator_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('num1', response.data)

    def test_calculator_api_post_subtraction_reject_missing_operand(self):
        """FR-002-NEG-002: Reject requests with missing required operand"""
        data = {'operation': '-', 'num1': 5.0}
        response = self.client.post(self.calculator_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('num2', response.data)

    def test_calculator_api_post_multiplication_positive(self):
        """FR-003-TC-001: Perform standard floating-point multiplication"""
        data = {'operation': '*', 'num1': 123.45, 'num2': 2.0}
        response = self.client.post(self.calculator_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn('result', response.data)
        self.assertEqual(response.data['result'], 246.9)

    def test_calculator_api_post_multiplication_negative_and_zero(self):
        """FR-003-TC-002: Multiply with negative and zero operands"""
        data = {'operation': '*', 'num1': -7.5, 'num2': 0.0}
        response = self.client.post(self.calculator_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn('result', response.data)
        self.assertEqual(response.data['result'], 0.0)

    def test_calculator_api_post_multiplication_reject_missing_operand(self):
        """FR-003-TC-003: Reject request with missing required operand"""
        data = {'operation': '*', 'num1': 10.0}
        response = self.client.post(self.calculator_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('num2', response.data)

    def test_calculator_api_post_multiplication_reject_non_numeric(self):
        """FR-003-TC-004: Reject request with non-numeric operand"""
        data = {'operation': '*', 'num1': 5.0, 'num2': 'not_a_number'}
        response = self.client.post(self.calculator_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('num2', response.data)

    def test_calculator_api_post_division_positive(self):
        """FR-004-POS-001: Successfully divide two positive floating-point numbers"""
        data = {'operation': '/', 'num1': 10.5, 'num2': 2.0}
        response = self.client.post(self.calculator_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn('result', response.data)
        self.assertEqual(response.data['result'], 5.25)

    def test_calculator_api_post_division_negative_and_fractional(self):
        """FR-004-POS-002: Successfully divide floating-point numbers including negative and fractional values"""
        data = {'operation': '/', 'num1': -7.5, 'num2': 2.5}
        response = self.client.post(self.calculator_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn('result', response.data)
        self.assertEqual(response.data['result'], -3.0)

    def test_calculator_api_post_division_reject_division_by_zero(self):
        """FR-004-NEG-001: Reject division operation when denominator is zero"""
        data = {'operation': '/', 'num1': 15.0, 'num2': 0.0}
        response = self.client.post(self.calculator_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('non_field_errors', response.data)
        self.assertEqual(response.data['non_field_errors'][0], 'Cannot divide by zero.')

    def test_calculator_api_post_division_reject_non_numeric_numerator(self):
        """FR-004-NEG-002: Reject division operation with non-numeric numerator input"""
        data = {'operation': '/', 'num1': 'invalid_number', 'num2': 5.0}
        response = self.client.post(self.calculator_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('num1', response.data)

    def test_calculator_api_get_last_calculation(self):
        """Test the GET endpoint to retrieve the last calculation."""
        data = {'operation': '+', 'num1': 10.0, 'num2': 5.0}
        self.client.post(self.calculator_url, data, format='json')

        response = self.client.get(self.calculator_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['num1'], 10.0)
        self.assertEqual(response.data['num2'], 5.0)
        self.assertEqual(response.data['operation'], '+')
        self.assertEqual(response.data['result'], 15.0)

    def test_calculator_api_get_no_calculations(self):
        """Test the GET endpoint when there are no calculations."""
        Calculation.objects.all().delete()

        response = self.client.get(self.calculator_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], 0.0)

    def test_calculator_api_delete_reset(self):
        """Test the DELETE endpoint to reset the calculator."""
        data1 = {'operation': '+', 'num1': 10.0, 'num2': 5.0}
        self.client.post(self.calculator_url, data1, format='json')
        data2 = {'operation': '*', 'num1': 2.0, 'num2': 6.0}
        self.client.post(self.calculator_url, data2, format='json')

        response = self.client.delete(self.calculator_url)
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)

        self.assertEqual(Calculation.objects.count(), 0)
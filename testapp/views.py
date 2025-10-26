from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import Calculation
from .serializers import CalculationSerializer


class CalculatorAPIView(APIView):
    """
    API endpoint for performing basic calculator operations.
    """

    def post(self, request):
        """
        Performs a calculation based on the provided data.
        """
        serializer = CalculationSerializer(data=request.data)
        if serializer.is_valid():
            num1 = serializer.validated_data['num1']
            num2 = serializer.validated_data['num2']
            operation = serializer.validated_data['operation']

            try:
                if operation == '+':
                    result = num1 + num2
                elif operation == '-':
                    result = num1 - num2
                elif operation == '*':
                    result = num1 * num2
                elif operation == '/':
                    result = num1 / num2
                else:
                    return Response({"error": "Invalid operation"}, status=status.HTTP_400_BAD_REQUEST)

                calculation = Calculation(operation=operation, num1=num1, num2=num2, result=result)
                calculation.save()  # Persist the calculation (optional)

                serializer = CalculationSerializer(calculation)  # serialize the calculation to response
                return Response(serializer.data, status=status.HTTP_200_OK)

            except Exception as e:
                return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


    def get(self, request):
        """
        Returns the last calculation performed.
        """
        try:
            last_calculation = Calculation.objects.latest('id')
            serializer = CalculationSerializer(last_calculation)
            return Response(serializer.data, status=status.HTTP_200_OK)
        except Calculation.DoesNotExist:
            return Response({"result": 0.0}, status=status.HTTP_200_OK)


    def delete(self, request):
        """
        Resets the calculator by deleting all calculations.
        """
        Calculation.objects.all().delete()
        return Response({"message": "Calculator reset"}, status=status.HTTP_204_NO_CONTENT)
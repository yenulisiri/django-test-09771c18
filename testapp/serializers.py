from django.contrib.auth.models import User
from rest_framework import serializers
from .models import Calculation


class CalculationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Calculation
        fields = '__all__'  # Include all fields from the Calculation model

    def validate(self, data):
        """
        Validate the input data.  This currently doesn't implement all the
        error handling/validation that could be done, but serves as an example.
        """
        if data['operation'] == '/' and data['num2'] == 0:
            raise serializers.ValidationError("Cannot divide by zero.")
        return data
from rest_framework import serializers
from .models import Student3
class Stu_serial(serializers.ModelSerializer):
    class Meta:
        model = Student3
        fields = '__all__'
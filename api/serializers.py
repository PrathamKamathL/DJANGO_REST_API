from rest_framework import serializers

from .models import Student


#ModelSearializer automatically converts Django model into JSON format
class StudentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Student
        fields = '__all__'



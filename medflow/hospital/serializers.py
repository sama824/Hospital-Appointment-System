from .models import Department, GeneralHistoryQuestion, GeneralHistoryAnswer, MedicalHistory, HistoryEntry, Appointment
from rest_framework import serializers



class DepartmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Department
        fields = ['id', 'name', 'description']

class GeneralHistoryQuestionSerializer(serializers.ModelSerializer):
    class Meta:
        model = GeneralHistoryQuestion
        fields = ['id', 'question', 'question_type']

class GeneralHistoryAnswerSerializer(serializers.ModelSerializer):
    class Meta:
        model = GeneralHistoryAnswer
        fields = ['id', 'patient', 'question', 'answer_text', 'answer_boolean']



class HistoryEntrySerializer(serializers.ModelSerializer):
    class Meta:
        model = HistoryEntry
        fields = ['id', 'medicalhistory', 'content', 'date']


class MedicalHistorySerializer(serializers.ModelSerializer):
    entries = HistoryEntrySerializer(many = True , read_only = True)

    class Meta:
        model = MedicalHistory
        fields = ['id', 'patient', 'title' , "entries"]

    

class AppointmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Appointment
        fields = ['id', 'patient', 'doctor', 'date', 'time', 'queue_number', 'status']

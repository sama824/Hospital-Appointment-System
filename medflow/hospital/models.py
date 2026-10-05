from django.db import models


# Create your models here.
class Department(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()

    def __str__(self):
        return self.name




class GeneralHistoryQuestion(models.Model):
    question = models.TextField()
    question_type = models.CharField(max_length=20, choices=[
        ('text', 'Text'),
        ('boolean', 'Yes/No'),
    ])


    def __str__(self):
        return self.question


class  GeneralHistoryAnswer(models.Model):
    patient = models.ForeignKey("users.Patient", on_delete=models.CASCADE , related_name= 'general_history')
    question = models.ForeignKey(GeneralHistoryQuestion, on_delete=models.CASCADE)
    answer_text = models.TextField( null=True, blank=True)
    answer_boolean = models.BooleanField(null=True, blank=True)

    def __str__(self):
        return f"{self.patient.user.username} - {self.question.question}"




class MedicalHistory (models.Model):
    patient = models.ForeignKey ("users.Patient", on_delete=models.CASCADE)
    title = models.CharField(max_length=30)

    def __str__ (self):
        return self.title


class HistoryEntry (models.Model):
    medicalhistory = models.ForeignKey(MedicalHistory, on_delete=models.CASCADE , related_name= "entries")
    content = models.TextField()
    date = models.DateField()




class Appointment (models.Model):
    patient = models.ForeignKey("users.Patient", on_delete=models.CASCADE)
    doctor = models.ForeignKey("users.Doctor", on_delete=models.CASCADE)
    date = models.DateField()
    time = models.TimeField()
    queue_number = models.IntegerField()
    status = models.CharField(max_length=20, choices=[
        ('waiting', 'Waiting'),
        ('completed', 'Completed'),
        ('cancelled', 'Cancelled'),
    ])


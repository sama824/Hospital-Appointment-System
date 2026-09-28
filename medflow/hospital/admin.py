from django.contrib import admin
from .models import *
# Register your models here.
admin.site.register(Appointment)
admin.site.register(Department) 
admin.site.register(GeneralHistoryQuestion)
admin.site.register(GeneralHistoryAnswer)
admin.site.register(MedicalHistory)
admin.site.register(HistoryEntry)

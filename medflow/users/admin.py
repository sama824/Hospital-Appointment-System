from django.contrib import admin
from .models import User, Patient, Assistant, Doctor
# Register your models here.
admin.site.register(User)
admin.site.register(Patient)    
admin.site.register(Assistant)
admin.site.register(Doctor)

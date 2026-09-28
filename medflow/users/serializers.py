from .models import User, Patient, Assistant, Doctor
from rest_framework import serializers
from hospital.serializers import GeneralHistoryAnswerSerializer , GeneralHistoryQuestionSerializer
from hospital.models import GeneralHistoryAnswer


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id',
         'username',
         'email', 
         'first_name', 
         'last_name', 
         'role', 
         'phone_number', 
         'profile_picture'
        ]


class PatientSerializer(serializers.ModelSerializer):
    user = UserSerializer()
    class Meta:
        model = Patient
        fields = ['id', 'user', 'date_of_birth', 'address', 'gender']

class DoctorSerializer(serializers.ModelSerializer):
    user = UserSerializer()
    class Meta:
        model = Doctor
        fields = ['id', 'user', 'description', 'department', 'assistant']

class AssistantSerializer(serializers.ModelSerializer):
    user = UserSerializer()
    class Meta:
        model = Assistant
        fields = ['id', 'user', 'department']

class UserRegistrationSerializer(serializers.ModelSerializer , ):
    class Meta:
        model =User
        fields = ['id',
         'username',
         'email', 
         'first_name', 
         'last_name', 
         'phone_number', 
         'profile_picture',
         'password'

        ]
    def create (self , validated_data):
        validated_data['role']= "patient"
        user = User.objects.create_user(**validated_data)
        user.save()
        return user 


class PatientRegistrationSerializer(serializers.ModelSerializer):
    user = UserRegistrationSerializer()
    class Meta:
        model = Patient
        fields= [
            'user',
            'date_of_birth',
            'address',
            'gender',
            
        ]

    def create (self , validated_data):
        user_data= validated_data.pop ('user')
        user = UserRegistrationSerializer().create(user_data)
        patient = Patient.objects.create(
            user=user , **validated_data
        )
        return patient



    

class RegistrationSerializer(serializers.ModelSerializer , ):
    class Meta:
            model =User
            fields = ['id',
         'username',
         'email', 
         'first_name', 
         'last_name', 
         'phone_number', 
         'profile_picture',
         "role",
         'password'

        ]
    def create (self , validated_data):
        user = User.objects.create_user(**validated_data)
        user.save()
        return user 


class   DoctorRegistrationSerializer (serializers.ModelSerializer):
    user = RegistrationSerializer()
    class Meta:
        model= Doctor
        fields=['id', 
                'user', 
                'description', 
                'department', 
                'assistant'

        ]
    def create(self , validated_data):
        user_data=validated_data.pop("user")
        user = RegistrationSerializer().create(user_data)
        doctor= Doctor.objects.create(user=user , **validated_data)
        return doctor



class   AssistantRegistrationSerializer (serializers.ModelSerializer):
    user = RegistrationSerializer()
    class Meta:
        model = Assistant
        fields = ['id', 'user', 'department']
        
        
    def create(self , validated_data):
        user_data=validated_data.pop("user")
        user = RegistrationSerializer().create(user_data)
        assistant= Assistant.objects.create(user=user , **validated_data)
        return assistant







    


       
from .models import User, Patient, Assistant, Doctor
from rest_framework import serializers
from hospital.serializers import GeneralHistoryAnswerSerializer , GeneralHistoryQuestionSerializer
from hospital.models import GeneralHistoryAnswer
from django.contrib.auth import authenticate
from rest_framework_simplejwt.tokens import RefreshToken


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id',
         'username',
         'email', 
         'first_name', 
         'last_name', 
         'phone_number', 
         'profile_picture'
        ]


class PatientSerializer(serializers.ModelSerializer):
    user = UserSerializer()
    class Meta:
        model = Patient
        fields = ['id', 'user', 'date_of_birth', 'address', 'gender']
        read_only_fields = ['id']

    def update(self, instance, validated_data):
        user_data = validated_data.pop('user' , {})

        user = instance.user

        for attr, value in user_data.items():
            setattr(user, attr, value)

        user.save()

        for attr, value in validated_data.items():
            setattr(instance, attr, value)

        instance.save()

        return instance

class DoctorSerializer(serializers.ModelSerializer):
    user = UserSerializer()
    class Meta:
        model = Doctor
        fields = ['id', 'user', 'description', 'department', 'assistant']
        read_only_fields = ['id']

    def update(self, instance, validated_data):
        user_data = validated_data.pop('user' , {})

        user = instance.user

        for attr, value in user_data.items():
            setattr(user, attr, value)

        user.save()

        for attr, value in validated_data.items():
            setattr(instance, attr, value)

        instance.save()

        return instance

class AssistantSerializer(serializers.ModelSerializer):
    user = UserSerializer()
    class Meta:
        model = Assistant
        fields = ['id', 'user', 'department']
        read_only_fields = ['id']

    def update(self, instance, validated_data):
        user_data = validated_data.pop('user' , {})

        user = instance.user

        for attr, value in user_data.items():
            setattr(user, attr, value)

        user.save()

        for attr, value in validated_data.items():
            setattr(instance, attr, value)

        instance.save()

        return instance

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
        extra_kwargs = {
                    "password": {"write_only":True}
                }
        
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
        extra_kwargs = {
            "password": {"write_only":True}
        }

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


class LogInSerializer (serializers.Serializer):
   username = serializers.CharField()
   password = serializers.CharField(write_only = True)
   def validate(self, data):
        username = data.get('username')
        password = data.get('password')

        user = authenticate(
            username=username,
            password=password
        )
        if user is None:
            raise serializers.ValidationError(
                "Invalid username or password."
            )
        refresh = RefreshToken.for_user(user)
        return {
            'refresh': str(refresh),
            'access': str(refresh.access_token),
        }

class ChangePasswordSerializer(serializers.Serializer):
    old_password = serializers.CharField(write_only=True)
    new_password = serializers.CharField(write_only=True)

    def validate_old_password(self, value):
        user = self.context['request'].user
        if not user.check_password(value):
            raise serializers.ValidationError("Old password is incorrect.")
        return value

    def validate_new_password(self, value):
       
        if len(value) < 8:
            raise serializers.ValidationError("New password must be at least 8 characters long.")
        return value

    def save(self, **kwargs):
        user = self.context['request'].user
        user.set_password(self.validated_data['new_password'])
        user.save()
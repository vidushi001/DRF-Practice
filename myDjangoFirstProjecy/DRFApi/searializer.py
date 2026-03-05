from .models import empmodel,city
from rest_framework import serializers
from django.contrib.auth.models import User
from django.contrib.auth import authenticate
class city(serializers.ModelSerializer):
    class Meta:
        model = city
        fields=['city']
    
class empserializer(serializers.ModelSerializer):
    # city = city() it did not work in insert
    class Meta:
        model = empmodel
        fields = '__all__'
        # depth = 1
    def validate_empId(self,value):
        # empId must be positive
        if value < 1:
            raise serializers.ValidationError("Not a valid emp id.")

        qs = empmodel.objects.filter(empId=value)
        print("self.instance",self.instance)
        # If PUT/PATCH request → exclude current object
        if self.instance:
            qs = qs.exclude(pk=self.instance.pk)

        if qs.exists():
            raise serializers.ValidationError("Emp id already exists.")

        return value

class registersearializer(serializers.Serializer):
    username = serializers.CharField()
    email = serializers.CharField()
    password = serializers.CharField()
    print("username",username,email,password)
    def validate_username(self,value):
        if not value:
            raise searializers.ValidationError("Empty username.")
        elif User.objects.filter(username=value).exists():
            raise serializers.ValidationError("Username already taken")
        return value 
    def validate_email(self,value):
        if not value:
            raise serializers.ValidationError("Empty email.")
        elif value and User.objects.filter(email=value).exists():
            raise searializers.ValidationError("email already taken") 
        return value      
    def validate_password(self,value):
        if not value:
            raise searializers.ValidationError("password is blank")
        elif len(value)<8:
            raise serializers.ValidationError("Week password")   
        return value    
    
    def create(self,validated_data):
        user = User.objects.create_user(
            username=validated_data['username'],
            email=validated_data['email']
        )
        user.set_password(validated_data['password'])
        user.save()
        return validated_data   

class loginserializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField()

    def validate(self, data):
        username = data.get('username')
        password = data.get('password')

        if not username or not password:
            raise serializers.ValidationError("Username and password are required")

        user = authenticate(username=username, password=password)

        if not user:
            raise serializers.ValidationError("Invalid username or password")
        data['user'] = user   # ✅ attach USER INSTANCE
        return data
  





      


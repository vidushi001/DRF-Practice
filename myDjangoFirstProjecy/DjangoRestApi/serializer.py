from rest_framework import serializers
from .models import Student, classRoom
from django.contrib.auth.models import User

class classRoomSerializer(serializers.ModelSerializer):
    class Meta:
        model = classRoom
        fields = [ 'room_name']

class StudentSerializer(serializers.ModelSerializer):
    # class_room = classRoomSerializer()
    # SerializerMethodField is used to get the custom field from the model ,function name should be get_field_name
    # userName = serializers.SerializerMethodField()
    # def get_userName(self, obj):
    #     return obj.name + " - " + str(obj.age) + " - " + str(obj.class_std)
    # SerializerMethodField is used to get the custom field from the model

    class Meta:
        model = Student
        fields = '__all__'
        depth = 1 # to get the related data of the class_room
        # fields = '__all__' to get all the fields
        #exclude = ['id'] to exclude the id field

    # validate single field using validate_field_name method
    def validate_age(self, value):
        if value < 4:
            raise serializers.ValidationError("Age must be greater than 4")
        return value
    def validate_class_std(self, value):
        if value < 1:
            raise serializers.ValidationError("Class must be greater than 0")
        return value
    # validate all the fields using validate method
    # def validate(self, data):
    #     if data['age'] < 4:
    #         raise serializers.ValidationError("Age must be greatert than 4")
    #     if data['class_std'] < 1:
    #         raise serializers.ValidationError("Class must be greatert than 0")
    #     return data

class UserSerializer(serializers.Serializer):
    username = serializers.CharField(max_length=100)
    password = serializers.CharField(max_length=100)
    email = serializers.EmailField(max_length=100)
    def validate_email(self, value):
        users = User.objects.filter(email=value)
        if users.exists():
            raise serializers.ValidationError("Email already exists")
        elif not '@' in value or not '.' in value: # not include @ or . in value
            raise serializers.ValidationError("Email must be a valid email address")
        return value
    def validate_username(self, value):
        users = User.objects.filter(username=value)
        if users.exists():
            raise serializers.ValidationError("Username already exists")
        elif len(value) < 3 and value.isalpha():
            raise serializers.ValidationError("Username must be at least 3 characters long and must be alphabetic")
        return value
    def validate_password(self, value):
        if len(value) < 8:
            raise serializers.ValidationError("Password must be at least 8 characters long")
        return value
    def create(self, validated_data):
        print("validated_data create",validated_data)
        user = User.objects.create(username=validated_data['username'], email=validated_data['email'])
        user.set_password(validated_data['password'])
        user.save()
        return user
    def update(self, instance, validated_data):
        print("validated_data update",validated_data)
        instance.username = validated_data.get('username', instance.username)
        instance.set_password(validated_data['password'])
        instance.email = validated_data.get('email', instance.email)
        instance.save()
        return instance
    def delete(self, instance):
        print("validated_data delete",instance)
        instance.delete()
        return instance


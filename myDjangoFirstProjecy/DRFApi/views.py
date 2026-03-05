
from rest_framework.response import Response
from rest_framework.decorators import api_view,authentication_classes,permission_classes
from rest_framework import status
from rest_framework.views import APIView
from .models import empmodel
from .searializer import empserializer,registersearializer,loginserializer
from django.shortcuts import get_object_or_404
from rest_framework.authtoken.models import Token
from rest_framework.permissions import IsAuthenticated,AllowAny
from rest_framework.authentication import TokenAuthentication

# Create your views here.
@authentication_classes([TokenAuthentication])
@permission_classes([IsAuthenticated])
@api_view(['GET'])
def getemployes(request):
    empdata = empmodel.objects.all()
    serializer = empserializer(empdata,many=True)
    return Response({'message': 'GET request received by decorator based view', 'data': serializer.data})

@api_view(['POST'])
def create_emp(request):
    print("request data",request.data)
    serializer = empserializer(data = request.data)  
    if serializer.is_valid():
        serializer.save()
        return Response({"message":"saved successfully","data":serializer.data})
    return Response(serializer.errors)   

class emplopee(APIView):
    permission_classes = [IsAuthenticated]
    def get(self,request):
        empdata = empmodel.objects.all()
        serializer = empserializer(empdata,many=True)
        return Response({'message': 'GET request received by class based view', 'data': serializer.data})

    def post(self,request):
        print("request data",request.data)
        serializer = empserializer(data = request.data)  
        if serializer.is_valid():
            serializer.save()
            return Response({"message":"saved successfully by class based view","data":serializer.data})
        return Response(serializer.errors)

    def put(self,request,pk):
        print("request put data",request.data)
        emp = empmodel.objects.get(empId=pk)
        serializer = empserializer(emp,data = request.data)  
        if serializer.is_valid():
            serializer.save()
            return Response({"message":"Put update all object and require all object in request API","data":serializer.data})
        return Response(serializer.errors) 

    def patch(self,request,pk):
        print("request patch data",request.data)
        emp = empmodel.objects.get(empId=pk)
        serializer = empserializer(emp,data = request.data,partial=True)  
        if serializer.is_valid():
            serializer.save()
            return Response({"message":"Patch update partialt data and require partial object in request API","data":serializer.data})
        return Response(serializer.errors) 

    def delete(self,request):
        req=request.data
        print(req['empId'])
        empdata = empmodel.objects.get(empId=req['empId'])#IT RETURN ERROR OBJECT NOT AVAILABLE OR MORE THAN 1 AVAILABLE
        print("empdata",empdata)
        empdata.delete()
        return Response("delete API")    


class register(APIView):
    permission_classes = [AllowAny]
    def post(self,request):
        print(request.data)
        serializer = registersearializer(data=request.data)
        print("serializer",serializer)
        if serializer.is_valid():
            serializer.save()
            return Response({"message":"Created user successfully","data":serializer.data})
        return Response(serializer.errors)    



class login(APIView):
    permission_classes = [AllowAny]
    def post(self,request):
        serializer = loginserializer(data = request.data)
        if not serializer.is_valid():
            return Response(serializer.errors)
        user = serializer.validated_data['user'] 
        token, created  = Token.objects.get_or_create(user=user)
        return Response({
            "create":created,
            "message": "Login successful",
            "token": token.key,
            "username": user.username
        }, status=status.HTTP_200_OK)  



    


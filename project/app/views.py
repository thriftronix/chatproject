from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from django.contrib.auth.models import User
from django.contrib.auth.models import AbstractUser
from django.contrib.auth import authenticate, login, logout
from rest_framework.permissions import  IsAuthenticated
from .models import *



class SignupApi(APIView):
    def post(self, request):
        username = request.data.get('username')
        phone= request.data.get('phone')
        password= request.data.get('password')
        
        
        if not username or not password:
            return Response({"Username or Password Does not exists"})
        
        if User.objects.filter(username=username).exists():
            return Response({"username already exists"})
        
        user = User.objects.create_user(username=username, password= password)
        all_phones = Contact.objects.create(user=user, phone=phone)
        
        return Response({"User Successfully Created"})
    
    
class LoginApi(APIView):
    def post(self, request):
        phone = request.data.get('phone')
        password = request.data.get('password')
        
        if not phone or not password:
            return Response({"phone or password not added"})
        if phone:
            phone_object= Contact.objects.get(phone=phone)
            all_object= phone_object.user
            username= all_object.username
    
        user= authenticate(username=username, password= password)
        if user is not None:
            login(request, user)
            return Response("User Login Successfully")
        return Response("User Login Error")
    
class Logout(APIView):
        permission_classes = [IsAuthenticated] #must be addded before
        def post(self, request):
            logout(request)
            return Response({"User Logged Out"})
        
class Checklogin(APIView):
    def get(self, request):
        if request.user.is_authenticated:
            return Response({"User is Logged in.": True})
        return Response({"User is Logged Out": False})
    
class Getalluser(APIView):
        permission_classes = [IsAuthenticated]
        def get(self, request):
            user= User.objects.exclude(id=request.user.id).exclude(is_superuser=True)
            data=[{"id":u.id, "username":u.username} for u in user]
            return Response(data)

class Creteprivateroom( APIView):
    permission_classes= [IsAuthenticated]
    def post(self, request):
        other_user= request.data.get('reciever')
        users_id = sorted([request.user.id, other_user])    
        room_name =f"{users_id[0]}_{users_id[1]}"
        room, created = Room.objects.get_or_create(
            name=room_name,
            defaults={'created_by': request.user}
        )
        return Response({"room":{"id" : room.id, "room_name": room_name}}, status=201)
    
class PostMessage(APIView):
    permission_classes= [IsAuthenticated]
    def post(self, request):
        room = request.data.get('room_id')
        text = request.data.get('text_message')
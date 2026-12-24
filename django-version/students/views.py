from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.shortcuts import render
from django.views.decorators.csrf import ensure_csrf_cookie
from rest_framework import viewsets
from rest_framework.decorators import (
    action, api_view, authentication_classes, permission_classes)
 
import mlcore

from rest_framework.permissions import AllowAny
from rest_framework.response import Response
 
from .models import Student
from .serializers import StudentSerializer
 
 
@ensure_csrf_cookie
def index(request):
    """Serve the single page and set the CSRF cookie for JavaScript."""
    return render(request, "index.html")
 
 
@api_view(["POST"])
@authentication_classes([])
@permission_classes([AllowAny])
def register(request):
    username = str(request.data.get("username", "")).strip()
    password = str(request.data.get("password", ""))
    if len(username) < 3 or len(password) < 6:
        return Response(
            {"error": "Username min 3, password min 6 characters"},
            status=400)
    if User.objects.filter(username=username).exists():
        return Response({"error": "Username already taken"}, status=409)
    user = User.objects.create_user(username=username, password=password)
    login(request, user)
    return Response({"username": user.username}, status=201)
 
 
@api_view(["POST"])
@authentication_classes([])
@permission_classes([AllowAny])
def login_view(request):
    user = authenticate(
        request,
        username=str(request.data.get("username", "")),
        password=str(request.data.get("password", "")))
    if user is None:
        return Response({"error": "Wrong username or password"},
                        status=401)
    login(request, user)
    return Response({"username": user.username})
 
 
@api_view(["POST"])
@permission_classes([AllowAny])
def logout_view(request):
    logout(request)
    return Response({"ok": True})
 
 
@api_view(["GET"])
def me(request):
    return Response({"username": request.user.username})
 
 
class StudentViewSet(viewsets.ModelViewSet):
    serializer_class = StudentSerializer
    http_method_names = ["get", "post", "delete", "head", "options"]
 
    def get_queryset(self):
        # Ownership rule: a teacher sees only their own students
        return Student.objects.filter(owner=self.request.user)
 
    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)
 
    @action(detail=True, methods=["get"])
    def predict(self, request, pk=None):
        student = self.get_object()
        chance = mlcore.pass_chance(
            student.hours, student.attendance, student.previous)
        if chance is None:
            return Response(
                {"error": "Model not found. Run: python manage.py train_model"},
                status=503)
        return Response({"pass_chance": chance,
                         "risk": mlcore.risk_level(chance)})


from django.shortcuts import render, redirect
from django.contrib.auth import login
from django.contrib.auth.models import User
from django.views.decorators.csrf import csrf_exempt
from rest_framework import permissions
from rest_framework.decorators import api_view, permission_classes, throttle_classes
from rest_framework.response import Response
from rest_framework.throttling import UserRateThrottle
from rest_framework_simplejwt.views import TokenObtainPairView
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer
from django.db import transaction


class FivePerMinuteThrottle(UserRateThrottle):
    rate = '5/min'


def index(request):
    return render(request, 'hello.html')


@api_view(['GET'])
@permission_classes([permissions.IsAuthenticated])
@throttle_classes([FivePerMinuteThrottle])
def hello_api(request):
    return Response({'message': 'HELLO WORLD'})


@csrf_exempt
def signup_page(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        if not username or not password:
            return render(request, 'signup.html', {'error': 'Username and password required'})
        if User.objects.filter(username=username).exists():
            return render(request, 'signup.html', {'error': 'Username already exists'})
        with transaction.atomic():
            user = User.objects.create_user(username=username, password=password)
        return redirect('login')
    return render(request, 'signup.html')


@csrf_exempt
def login_page(request):
    # Render a page that uses AJAX to obtain JWT via DRF endpoint
    return render(request, 'login.html')

# Create your views here.

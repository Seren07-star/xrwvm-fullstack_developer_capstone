from django.contrib.auth.models import User
from django.contrib.auth import logout, login, authenticate
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import logging
import json
from .models import CarMake, CarModel
from .populate import initiate

logger = logging.getLogger(__name__)

@csrf_exempt
def login_user(request):
    data = json.loads(request.body)
    user = authenticate(username=data['userName'], password=data['password'])
    res = {"userName": data['userName']}
    if user is not None:
        login(request, user)
        res = {"userName": data['userName'], "status": "Authenticated"}
    return JsonResponse(res)

def logout_request(request):
    logout(request)
    return JsonResponse({"userName": ""})

@csrf_exempt
def registration(request):
    data = json.loads(request.body)
    username = data['userName']
    if User.objects.filter(username=username).exists():
        return JsonResponse({"userName": username, "error": "Already Registered"})
    user = User.objects.create_user(
        username=username, first_name=data['firstName'],
        last_name=data['lastName'], password=data['password'], email=data['email']
    )
    login(request, user)
    return JsonResponse({"userName": username, "status": "Authenticated"})

def get_cars(request):
    if CarMake.objects.filter().count() == 0:
        initiate()
    cars = [{"CarModel": m.name, "CarMake": m.car_make.name} for m in CarModel.objects.select_related('car_make')]
    return JsonResponse({"CarModels": cars})

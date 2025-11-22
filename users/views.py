from django.http import JsonResponse
from django.contrib.auth.models import User
from django.contrib.auth import authenticate
from django.views.decorators.csrf import csrf_exempt
import json

# TEMP USER "TOKENS" until we build real JWTs
fake_tokens = {}   # token -> username


@csrf_exempt
def register_user(request):
    if request.method != 'POST':
        return JsonResponse({"error": "POST only"}, status=400)

    data = json.loads(request.body)

    username = data.get('username')
    password = data.get('password')

    if User.objects.filter(username=username).exists():
        return JsonResponse({"error": "User already exists"}, status=400)

    User.objects.create_user(username=username, password=password)

    return JsonResponse({"message": "User created successfully"})


@csrf_exempt
def login_user(request):
    if request.method != 'POST':
        return JsonResponse({"error": "POST only"}, status=400)

    data = json.loads(request.body)

    username = data.get('username')
    password = data.get('password')

    user = authenticate(username=username, password=password)

    if not user:
        return JsonResponse({"error": "Invalid credentials"}, status=401)

    # create a fake token just for testing
    token = f"token-{username}"

    fake_tokens[token] = username

    return JsonResponse({
        "message": "Login successful",
        "token": token,
        "user": username
    })


def current_user(request):
    token = request.headers.get('Authorization')

    if not token or token not in fake_tokens:
        return JsonResponse({"authenticated_user": None})

    username = fake_tokens[token]

    return JsonResponse({"authenticated_user": username})

def logout_user(request):
    token = request.headers.get('Authorization')
    if token in fake_tokens:
        del fake_tokens[token]
    return JsonResponse({"message": "Logged out"})


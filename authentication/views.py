from rest_framework.decorators import api_view, permission_classes, throttle_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework import status
from .models import Customer
from .serializers import RegisterSerializer, LoginSerializer
from rest_framework_simplejwt.tokens import RefreshToken

from core.utils.dj_throttle_rtl import LoginUserThrottle, LoginAnonThrottle, RegisterUserThrottle, RegisterAnonThrottle

# Password Hashing with bcrypt
import bcrypt

# rate limit
# from ratelimit.decorators import ratelimit

# Generate JWT tokens
def get_tokens_for_user(customer):
    refresh = RefreshToken.for_user(customer)
    return {
        'refresh': str(refresh),
        'access': str(refresh.access_token),
    }

@api_view(['POST'])
# @ratelimit(key='ip', rate='3/m', block=True)
@throttle_classes([RegisterUserThrottle, RegisterAnonThrottle])
def register_user(request):
    serializer = RegisterSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response({"message": "Customer registered successfully"}, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['POST'])
# @ratelimit(key='ip', rate='5/m', block=True)
@throttle_classes([LoginUserThrottle, LoginAnonThrottle])
def login_user(request):
    serializer = LoginSerializer(data=request.data)
    if serializer.is_valid():
        email = serializer.validated_data['email']
        password = serializer.validated_data['password']

        try:
            customer = Customer.objects.get(email=email)
        except Customer.DoesNotExist:
            return Response({"error": "Invalid credentials"}, status=status.HTTP_401_UNAUTHORIZED)

        if bcrypt.checkpw(password.encode('utf-8'), customer.password.encode('utf-8')):
            tokens = get_tokens_for_user(customer)
            return Response({
                "message": "Login successful",
                "tokens": tokens,
                "customer": {
                    "email": customer.email,
                    "username": customer.username,
                    "role": customer.role
                }
            }, status=status.HTTP_200_OK)
        else:
            return Response({"error": "Invalid credentials"}, status=status.HTTP_401_UNAUTHORIZED)

    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def profile(request):
    user = request.user
    return Response({
        "email": user.email,
        "username": user.username,
        "role": user.role,
        "created_at": user.created_at
    })
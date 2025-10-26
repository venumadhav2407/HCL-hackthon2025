from rest_framework.decorators import api_view, permission_classes, throttle_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework import status
from .models import Account
from .serializers import AccountSerializer
from authentication.permission import IsAdmin, IsStaff, IsOwnerOrStaff
from core.utils.responses import success_response, error_response

from core.utils.dj_throttle_rtl import LoginUserThrottle, LoginAnonThrottle, RegisterUserThrottle, RegisterAnonThrottle,  TransactionUserThrottle


# from ratelimit.decorators import ratelimit

@api_view(['POST'])
@permission_classes([IsAuthenticated])
def create_account(request):
    data = request.data.copy()
    data['owner'] = request.user.id  # attach logged-in user as owner
    serializer = AccountSerializer(data=data)
    if serializer.is_valid():
        serializer.save()
        return success_response("Account created successfully", serializer.data, status=201)
    return error_response("Account creation failed", serializer.errors)

@api_view(['GET'])
@permission_classes([IsAuthenticated, IsStaff])
def list_accounts(request):
    # Admin/Staff can view all accounts
    accounts = Account.objects.all()
    serializer = AccountSerializer(accounts, many=True)
    return success_response("Accounts retrieved successfully", serializer.data)

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def view_account(request, account_id):
    try:
        account = Account.objects.get(id=account_id)
    except Account.DoesNotExist:
        return error_response("Account not found", status=404)

    # check if owner or staff/admin
    if account.owner != request.user and request.user.role not in ['ADMIN', 'STAFF']:
        return error_response("Permission denied", status=403)

    serializer = AccountSerializer(account)
    return success_response("Account retrieved", serializer.data)


# Deposit

@api_view(['PATCH'])
@permission_classes([IsAuthenticated])
@throttle_classes([TransactionUserThrottle])
def deposit(request, account_id):
    try:
        account = Account.objects.get(id=account_id)
    except Account.DoesNotExist:
        return Response({"error": "Account not found"}, status=status.HTTP_404_NOT_FOUND)

    # Only owner or staff/admin can deposit
    if account.owner != request.user and request.user.role not in ['ADMIN', 'STAFF']:
        return Response({"error": "Permission denied"}, status=status.HTTP_403_FORBIDDEN)

    amount = request.data.get('amount')
    if not amount or float(amount) <= 0:
        return Response({"error": "Invalid deposit amount"}, status=status.HTTP_400_BAD_REQUEST)

    account.balance += float(amount)
    account.save()
    return Response({"message": "Deposit successful", "balance": account.balance})


# Withdraw Money
@api_view(['PATCH'])
@permission_classes([IsAuthenticated])
# @ratelimit(key='ip', rate='10/m', block=True)
@throttle_classes([TransactionUserThrottle])
def withdraw(request, account_id):
    try:
        account = Account.objects.get(id=account_id)
    except Account.DoesNotExist:
        return Response({"error": "Account not found"}, status=status.HTTP_404_NOT_FOUND)

    # Only owner or staff/admin can withdraw
    if account.owner != request.user and request.user.role not in ['ADMIN', 'STAFF']:
        return Response({"error": "Permission denied"}, status=status.HTTP_403_FORBIDDEN)

    amount = request.data.get('amount')
    if not amount or float(amount) <= 0:
        return Response({"error": "Invalid withdrawal amount"}, status=status.HTTP_400_BAD_REQUEST)

    if account.balance < float(amount):
        return Response({"error": "Insufficient balance"}, status=status.HTTP_400_BAD_REQUEST)

    account.balance -= float(amount)
    account.save()
    return Response({"message": "Withdrawal successful", "balance": account.balance})
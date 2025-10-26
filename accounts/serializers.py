from rest_framework import serializers
from .models import Account
from core.utils.validators import validate_initial_deposit

class AccountSerializer(serializers.ModelSerializer):
    class Meta:
        model = Account
        fields = ['id', 'owner', 'account_type', 'balance', 'account_number']

    def validate_balance(self, value):
        account_type = self.initial_data.get('account_type')
        return validate_initial_deposit(value, account_type)

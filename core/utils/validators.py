from rest_framework import serializers

def validate_initial_deposit(value, account_type):
    """
    Validate the initial deposit based on account type.
    """
    min_balance = {
        'SAVINGS': 1000,
        'CURRENT': 5000,
    }
    if value < min_balance.get(account_type.upper(), 0):
        raise serializers.ValidationError(
            f"Minimum deposit for {account_type} account is {min_balance[account_type.upper()]}"
        )
    return value

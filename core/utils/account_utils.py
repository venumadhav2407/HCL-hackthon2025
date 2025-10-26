import random, datetime

def generate_account_number():
    
    """
        Generates a unique account number with the format:
        SBK-<YEAR>-<RANDOM_7_DIGITS>
        Example: SBK-2025-8451932
    """
    year = datetime.datetime.now().year
    return f"SBK-{year}-{random.randint(1000000, 9999999)}"

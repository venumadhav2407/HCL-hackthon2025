from rest_framework.throttling import UserRateThrottle, AnonRateThrottle

# Throttle for login: 5 requests per minute per user or IP
class LoginUserThrottle(UserRateThrottle):
    scope = 'login_user'

class LoginAnonThrottle(AnonRateThrottle):
    scope = 'login_anon'

# Throttle for registration: 3 requests per minute
class RegisterUserThrottle(UserRateThrottle):
    scope = 'register_user'

class RegisterAnonThrottle(AnonRateThrottle):
    scope = 'register_anon'

# Throttle for transactions: deposit/withdraw 10 requests per minute
class TransactionUserThrottle(UserRateThrottle):
    scope = 'transaction_user'

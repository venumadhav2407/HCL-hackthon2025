from django.urls import path
from .views import create_account, list_accounts, view_account, deposit, withdraw

urlpatterns = [
    path('create/', create_account, name='create-account'),
    path('', list_accounts, name='list-accounts'),
    path('<int:account_id>/', view_account, name='view-account'),
    path('<int:account_id>/deposit/', deposit, name='deposit'),
    path('<int:account_id>/withdraw/', withdraw, name='withdraw'),
]

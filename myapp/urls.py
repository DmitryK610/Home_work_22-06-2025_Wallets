from django.urls import path
from .views import wallet_operation, wallet_detail

urlpatterns = [
    path('api/v1/myapp/<uuid:wallet_uuid>/operation', wallet_operation, name='wallet-operation'),
    path('api/v1/myapp/<uuid:wallet_uuid>', wallet_detail, name='wallet-detail'),
]
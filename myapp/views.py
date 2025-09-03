from rest_framework.decorators import api_view
from .models import Wallet
from rest_framework.response import Response
from .serializers import WalletSerializer, OperationSerializer


@api_view(['POST'])
def wallet_operation(request, wallet_uuid):
    wallet = Wallet.objects.get(uuid=wallet_uuid)

    serializer = OperationSerializer(data=request.data)
    serializer.is_valid(raise_exception=True)

    data = serializer.validated_data
    operation_type = data['operation_type']
    amount = data['amount']

    if operation_type == 'DEPOSIT':
        wallet.balance += amount
    else:
        wallet.balance -= amount

    wallet.save()

    return Response(WalletSerializer(wallet).data)


@api_view(['GET'])
def wallet_detail(request, wallet_uuid):
    wallet = Wallet.objects.get(uuid=wallet_uuid)
    return Response(WalletSerializer(wallet).data)
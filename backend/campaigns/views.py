from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.shortcuts import get_object_or_404
from decimal import Decimal

from .models import Campaign
from .serializers import (
    CampaignSerializer,
    CampaignInputSerializer,
    DonationSerializer
)

class CampaignListView(APIView):
    def get(self, request):
        campaigns = Campaign.objects.filter(is_active=True)
        serializer = CampaignSerializer(campaigns, many=True)
        return Response(serializer.data)

    def post(self, request):
        print("Полученные данные:", request.data)  # Для отладки
        print("Файлы:", request.FILES)  # Для отладки
        
        serializer = CampaignInputSerializer(data=request.data)
        
        if serializer.is_valid():
            print("Данные валидны")
            try:
                campaign = serializer.save(
                    collected=0,
                    is_active=True
                )
                print("Кампания создана:", campaign.id)
                return Response({
                    'success': True,
                    'message': 'Сбор успешно создан!',
                    'campaign': CampaignSerializer(campaign).data
                }, status=status.HTTP_201_CREATED)
            except Exception as e:
                print("Ошибка при сохранении:", str(e))
                import traceback
                traceback.print_exc()
                return Response({
                    'success': False,
                    'error': str(e)
                }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
        else:
            print("Ошибки валидации:", serializer.errors)
            return Response({
                'success': False,
                'errors': serializer.errors
            }, status=status.HTTP_400_BAD_REQUEST)


class CampaignDetailView(APIView):
    def get(self, request, pk):
        campaign = get_object_or_404(Campaign, pk=pk, is_active=True)
        return Response(CampaignSerializer(campaign).data)
        
    def delete(self, request, pk):
        campaign = get_object_or_404(Campaign, pk=pk)
        campaign.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)



class CampaignDonateView(APIView):
    def patch(self, request, pk):
        campaign = get_object_or_404(Campaign, pk=pk, is_active=True)

        donation = DonationSerializer(data=request.data)
        if donation.is_valid():
            amount = donation.validated_data['amount']

            if amount <= 0:
                return Response(
                    {'success': False, 'error': 'Сумма должна быть положительной'},
                    status=status.HTTP_400_BAD_REQUEST
                )

            campaign.collected += amount

            if campaign.collected > campaign.goal:
                campaign.collected = campaign.goal

            campaign.save()

            return Response({
                'success': True,
                'message': f'Спасибо за пожертвование {amount} ₽!',
                'campaign': CampaignSerializer(campaign).data
            }, status=status.HTTP_200_OK)

        return Response({
            'success': False,
            'errors': donation.errors
        }, status=status.HTTP_400_BAD_REQUEST)

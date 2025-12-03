from django.urls import path
from .views import CampaignListView, CampaignDetailView, CampaignDonateView

urlpatterns = [
    path('campaigns', CampaignListView.as_view()),
    path('campaigns/<int:pk>', CampaignDetailView.as_view()),
    path('campaigns/<int:pk>/donate', CampaignDonateView.as_view()),
]

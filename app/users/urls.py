from django.urls import path 
from app.users.views import RegisterAPIView, ProfileAPIView

urlpatterns = [
    path("register", RegisterAPIView.as_view(), name ="register"), 
    path("profile", ProfileAPIView.as_view(), name ="profile"), 

]
from django.urls import path
from django.contrib.auth.views import LoginView,LogoutView
urlpatterns = [
    
    # path('login/', LoginView.as_view(template_name=""),name="log"),
    path('login/', LoginView.as_view()),
    path('logout/',LogoutView.as_view())
]

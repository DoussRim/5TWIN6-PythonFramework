from django.urls import path
from .views import Register
from django.contrib.auth.views import LoginView,LogoutView
urlpatterns = [
    
    # path('login/', LoginView.as_view(template_name=""),name="log"),
    path('login/', LoginView.as_view(),name="Login"),
    path('logout/',LogoutView.as_view(),name="Logout"),
    path('register/',Register,name="Register")
]

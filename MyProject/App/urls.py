from django.urls import path
from . import views

urlpatterns = [
    # path('Hello/<classe>',views.Hello,name="hello")
    path('Hello/',views.Hello,name="hello")
]

from django.urls import path
from .views import *
urlpatterns = [
    path('Liste/',listEvent),
    path('Liste-Filtered/',list_filtered,name='filtered'),
    path('Affiche/',Affiche.as_view(),name="Aff"),
    path('Ajout/',Ajout.as_view(),name='addEvent'),
    path('Update/<int:pk>',Update.as_view(),name='MAJ'),
    path('Details/<int:pk>',Details.as_view(),name='Det'),
    path('Delete/<int:pk>',Delete.as_view(),name='Del'),
    path('Participate/<int:id>',Participate,name='Part'),
    path('Cancel/<int:id>',Cancel,name='Cance'),
]

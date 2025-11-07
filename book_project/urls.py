from .views import salom_beruvchi
from django.urls import path

urlpatterns = [
    path('ber/', salom_beruvchi)

]
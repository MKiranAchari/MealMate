from django.urls import path
from . import views

urlpatterns = [
    path('signup/', view=views.handle_signup, name='handle_signup'), 
    path('login/', view=views.handle_login, name='handle_login'),
]

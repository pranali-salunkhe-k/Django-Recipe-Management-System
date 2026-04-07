from django.urls import path
from . import views

urlpatterns = [
    path('recipes/',views.recipes),
    path('updaterecipe/<int:id>/',views.update_recipe),
    path('deleterecipe/<int:id>/',views.delete_recipe),
    
    path('login/',views.login_page),
    path('register/',views.register_page),
    path('logout/',views.logout_page)
]

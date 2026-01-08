from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('recipe-detail/<str:id>/', views.recipe_detail, name='recipe-detail'),
    path('add-recipe/', views.add_recipe, name='add-recipe'),
    path('recipes/', views.recipe_list, name='recipe-list'),
    path('edit-recipe/<str:id>/', views.edit_recipe, name='edit-recipe'),
    path('delete-recipe/<str:id>/', views.delete_recipe, name='delete-recipe'),
]
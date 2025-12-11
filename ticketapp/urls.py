from django.urls import path
from . import views

urlpatterns = [
    #Favorite and delete favorite
    path('', views.search_events, name='search_events'),
    path("favorite/<str:event_id>/", views.favorite_event, name="favorite_event"),
    path("delete/<int:id>/", views.delete_favorite, name="delete_favorite"),

    #CRUD pages
    path('favorite/', views.favorites_list, name='favorite_list'),
    path('edit/<int:pk>/', views.edit_favorite, name='edit_favorite'),

]
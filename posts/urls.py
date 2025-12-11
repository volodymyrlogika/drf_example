from django.urls import path
from . import views

urlpatterns = [
    path('', views.post_list, name='post_list'),

    ### DRF API View
    path('api/posts/', views.PostListAPIView.as_view(), name='post_list_api'),

]
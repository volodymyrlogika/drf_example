from django.shortcuts import render
from django.views.generic import ListView
from .models import Post    
from rest_framework.generics import ListAPIView
from rest_framework.pagination import PageNumberPagination
from .serializers import PostSerializer


class PostPaginator(PageNumberPagination):
    page_size = 3
    page_size_query_param = 'page_size'
    max_page_size = 100


class PostListAPIView(ListAPIView):
    queryset = Post.objects.filter(is_published=True).order_by('-created_at')
    serializer_class = PostSerializer
    pagination_class = PostPaginator


def post_list(request):
    
    return render(request, 'post_list.html')
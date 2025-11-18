from django.urls import path
from main.views import category_list_view, CategorySingleView, ProductListCreateView, ProductSingleView

urlpatterns = [
    path('categories/', category_list_view),
    path('categories/<int:pk>/', CategorySingleView.as_view()),
    path('products/', ProductListCreateView.as_view()),
    path('products/<int:pk>/', ProductSingleView.as_view()),
]

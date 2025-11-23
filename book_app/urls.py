from django.urls import path
from .views import BookListApiView, BookCreateApiView, BookEditApiView, BookDeleteApiView, BookEditApiView, BookEditApiView

urlpatterns = [
    path('books/', BookListApiView.as_view(), name='books'),
    path('books/create/', BookCreateApiView.as_view(), name='books-create'),
    path('books/edit/<int:pk>/', BookEditApiView.as_view(), name='books-edit'),
    path('books/delete/<int:pk>/', BookDeleteApiView.as_view(), name='books-delete'),
    path('books/detail/<int:pk>/', BookEditApiView.as_view(), name='books-detail'),
    path('books/mix/<int:pk>/', BookEditApiView.as_view(), name='books-mix'),
]

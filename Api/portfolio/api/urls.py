from django.urls import path
from .views import ContactCreateView
from .views import NewsListView


urlpatterns = [
    path("contact/", ContactCreateView.as_view(), name="contact-create"),
    path('news/', NewsListView.as_view(), name='news-list'),
]

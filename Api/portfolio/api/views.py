from rest_framework import generics
from .models import Contact,News
from .serializers import ContactSerializer
from .serializers import NewsSerializer

class NewsListView(generics.ListAPIView):
    queryset = News.objects.all().order_by('-date')
    serializer_class = NewsSerializer
    
    
class ContactCreateView(generics.CreateAPIView):
    queryset = Contact.objects.all()
    serializer_class = ContactSerializer

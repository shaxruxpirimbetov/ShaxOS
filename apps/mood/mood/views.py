from rest_framework import generics, permissions
from rest_framework.response import Response
from apps.user.permissions import IsMine
from .models import Mood
from .serializers import MoodSerializer

class MoodListCreateAPIView(generics.ListCreateAPIView):
    serializer_class = MoodSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        if self.request.user.is_authenticated and self.request.user.is_superuser:
            return Mood.objects.all()
        return Mood.objects.filter(user=self.request.user)

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save(user=self.request.user)
        return Response(serializer.data, status=201)

class MoodDetailAPIView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Mood.objects.all()
    serializer_class = MoodSerializer
    permission_classes = [IsMine]
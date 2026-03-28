from rest_framework import viewsets, status
from rest_framework.response import Response
from rest_framework.decorators import action
from django.utils import timezone
from django.db.models import Count
from .models import Category, Habit, HabitLog
from .serializers import CategorySerializer, HabitSerializer, HabitLogSerializer
import datetime

class CategoryViewSet(viewsets.ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer

class HabitViewSet(viewsets.ModelViewSet):
    queryset = Habit.objects.all()
    serializer_class = HabitSerializer

    @action(detail=True, methods=['post'])
    def log(self, request, pk=None):
        habit = self.get_object()
        date_str = request.data.get('date', timezone.now().date().isoformat())
        completed = request.data.get('completed', True)
        
        try:
            if isinstance(completed, str):
                completed = completed.lower() == 'true'
            date_obj = datetime.datetime.strptime(date_str, '%Y-%m-%d').date()
        except ValueError:
            return Response({'error': 'Invalid date format. Use YYYY-MM-DD'}, status=status.HTTP_400_BAD_REQUEST)

        log, created = HabitLog.objects.get_or_create(habit=habit, date=date_obj)
        log.completed = completed
        log.save()
        
        serializer = HabitLogSerializer(log)
        return Response(serializer.data)

class HabitLogViewSet(viewsets.ModelViewSet):
    queryset = HabitLog.objects.all()
    serializer_class = HabitLogSerializer
    
    def get_queryset(self):
        queryset = HabitLog.objects.all()
        date = self.request.query_params.get('date', None)
        if date is not None:
            queryset = queryset.filter(date=date)
        return queryset

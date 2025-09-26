from django.shortcuts import render
from rest_framework.decorators import api_view
from rest_framework.response import Response

from .models import Movie
from .serializers import MovieSerializer

# Create your views here.
@api_view(['GET','POST','PUT','PATCH','DELETE'])
def movie_methods(request): #1. GET METHOD
    if request.method == 'GET':
        movie_obj = Movie.objects.all()
        serializer = MovieSerializer(movie_obj, many=True)
        return Response(serializer.data)
    elif request.method == 'POST': #2. POST METHOD
        serializer = MovieSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors)
    elif request.method == 'PUT': #3. PUT METHOD
        data = request.data
        obj = Movie.objects.get(id=data['id'])
        serializer = MovieSerializer(obj, data=data,partial=False)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors)
    elif request.method == 'PATCH': #4. PATCH METHOD
        data = request.data
        obj = Movie.objects.get(id=data['id'])
        serializer = MovieSerializer(obj, data=data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors)
    else: #5. DELETE METHOD
        data = request.data
        obj = Movie.objects.get(id=data['id'])
        obj.delete()
        return Response({'message':'Person Deleted'})
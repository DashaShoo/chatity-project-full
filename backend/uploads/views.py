from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.parsers import MultiPartParser, FormParser
import os
from uuid import uuid4
from django.core.files.storage import default_storage

class ImageUploadView(APIView):
    parser_classes = [MultiPartParser, FormParser]
    
    def post(self, request):
        if 'image' not in request.FILES:
            return Response(
                {'error': 'Не указан файл изображения'}, 
                status=status.HTTP_400_BAD_REQUEST
            )
        
        image_file = request.FILES['image']
        
        # Проверка типа файла
        allowed_types = ['image/jpeg', 'image/png', 'image/gif', 'image/webp', 'image/jpg']
        if image_file.content_type not in allowed_types:
            return Response(
                {'error': 'Неподдерживаемый тип файла. Допустимы: JPEG, PNG, GIF, WebP'}, 
                status=status.HTTP_400_BAD_REQUEST
            )
        
        # Проверка размера (максимум 5MB)
        if image_file.size > 5 * 1024 * 1024:
            return Response(
                {'error': 'Размер файла превышает 5MB'}, 
                status=status.HTTP_400_BAD_REQUEST
            )
        
        # Генерируем уникальное имя файла
        file_ext = os.path.splitext(image_file.name)[1]
        filename = f"{uuid4()}{file_ext}"
        
        # Сохраняем файл
        file_path = default_storage.save(f'campaigns/{filename}', image_file)
        
        # Возвращаем относительный URL
        return Response({
            'success': True,
            'url': request.build_absolute_uri(f'/media/{file_path}'),
            'filename': filename
        }, status=status.HTTP_201_CREATED)

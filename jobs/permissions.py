"""
Jobs app uchun ruxsatlar
"""
from rest_framework import permissions


class IsOwnerOrReadOnly(permissions.BasePermission):
    """
    Faqat egasi o'zgartirishi mumkin, boshqalar faqat o'qiy oladi
    """
    
    def has_object_permission(self, request, view, obj):
        # O'qish ruxsatlari barcha uchun
        if request.method in permissions.SAFE_METHODS:
            return True
        
        # Yozish ruxsatlari faqat egasi uchun
        return obj.created_by == request.user


class IsAdminOrReadOnly(permissions.BasePermission):
    """
    Faqat admin o'zgartirishi mumkin, boshqalar faqat o'qiy oladi
    """
    
    def has_permission(self, request, view):
        if request.method in permissions.SAFE_METHODS:
            return True
        
        return request.user and request.user.is_staff


class IsAuthenticatedOrReadOnlyForList(permissions.BasePermission):
    """
    Ro'yxat va batafsil ko'rish uchun autentifikatsiya shart emas,
    yaratish/yangilash uchun kerak
    """
    
    def has_permission(self, request, view):
        if view.action in ['list', 'retrieve']:
            return True
        
        return request.user and request.user.is_authenticated

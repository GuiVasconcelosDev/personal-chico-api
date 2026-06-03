from rest_framework import permissions
from django.contrib.auth.models import Group

class IsOwner(permissions.BasePermission):

    def has_object_permission(self, request, view, obj):
        return obj.author == request.user


class IsOwnerOrEditorReadOnly(permissions.BasePermission):
    """
    Permite que o owner edite/delete sua entrada.
    Permite que membros do grupo 'Editor' façam leitura de qualquer entrada.
    """

    def has_object_permission(self, request, view, obj):
        # Leitura é permitida para o owner ou para membros do grupo 'Editor'
        if request.method in permissions.SAFE_METHODS:
            return (obj.author == request.user or 
                    request.user.groups.filter(name='Editor').exists())
        
        # Escrita (POST, PUT, DELETE) é permitida apenas para o owner
        return obj.author == request.user
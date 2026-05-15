from http import HTTPStatus

from django.contrib.auth.mixins import LoginRequiredMixin
from django.http import JsonResponse
from django.views.generic import ListView

from projects.models import Project
from .models import Favorite


class FavoriteListView(LoginRequiredMixin, ListView):
    model = Favorite
    template_name = "favorites/favorite_list.html"
    context_object_name = "favorites"

    def get_queryset(self):
        return self.request.user.favorites.select_related("project")


def add_favorite(request, project_id):
    if not request.user.is_authenticated:
        return JsonResponse({"error": "Unauthorized"}, status=HTTPStatus.UNAUTHORIZED)

    project = Project.objects.filter(id=project_id).first()
    if not project:
        return JsonResponse({"error": "Project not found"}, status=HTTPStatus.NOT_FOUND)

    favorite, created = request.user.favorites.get_or_create(project=project)
    return JsonResponse({"status": "added"})


def remove_favorite(request, project_id):
    if not request.user.is_authenticated:
        return JsonResponse({"error": "Unauthorized"}, status=HTTPStatus.UNAUTHORIZED)

    request.user.favorites.filter(project_id=project_id).delete()
    return JsonResponse({"status": "removed"})

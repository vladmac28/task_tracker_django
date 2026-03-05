from django.urls import re_path
from apps.tasks.routing import websocket_urlpatterns as tasks_ws

websocket_urlpatterns = []
websocket_urlpatterns += tasks_ws

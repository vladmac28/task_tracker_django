import json
from channels.generic.websocket import AsyncWebsocketConsumer

class TasksConsumer(AsyncWebsocketConsumer):
    async def connect(self):
        # канал событий задач общий
        await self.channel_layer.group_add("tasks", self.channel_name)
        await self.accept()

    async def disconnect(self, close_code):
        await self.channel_layer.group_discard("tasks", self.channel_name)

    async def receive(self, text_data=None, bytes_data=None):
        # можно обрабатывать ping/команды; в демо игнорируем
        return

    async def event(self, event):
        # event["event"] already dict
        await self.send(text_data=json.dumps(event["event"]))

import logging

from django.conf import settings
from django.core.management.base import BaseCommand

from mqtt.client import build_client, connect_and_subscribe

logger = logging.getLogger(__name__)


class Command(BaseCommand):
    help = 'Start MQTT listener and print incoming messages.'

    def add_arguments(self, parser):
        parser.add_argument(
            '--topic',
            action='append',
            dest='topics',
            help='Topic to subscribe to. Can be provided multiple times.'
        )

    def handle(self, *args, **options):
        topics = options.get('topics') or settings.MQTT_TOPICS
        if isinstance(topics, str):
            topics = [topics]

        def on_message(client, userdata, msg):
            payload = msg.payload.decode('utf-8', errors='replace')
            self.stdout.write(f"{msg.topic}: {payload}")

        client = build_client(on_message=on_message)
        connect_and_subscribe(client, topics)
        self.stdout.write(
            f"Connected to {settings.MQTT_BROKER_HOST}:{settings.MQTT_BROKER_PORT}"
        )
        self.stdout.write(f"Subscribed to: {', '.join(topics)}")
        client.loop_forever()

import logging
from typing import Callable, Iterable, Optional

import paho.mqtt.client as mqtt
from django.conf import settings

logger = logging.getLogger(__name__)


def build_client(on_message: Optional[Callable] = None) -> mqtt.Client:
    client = mqtt.Client(client_id=settings.MQTT_CLIENT_ID, clean_session=True)
    if settings.MQTT_USERNAME or settings.MQTT_PASSWORD:
        client.username_pw_set(settings.MQTT_USERNAME, settings.MQTT_PASSWORD)
    if on_message is not None:
        client.on_message = on_message
    return client


def connect_and_subscribe(client: mqtt.Client, topics: Iterable[str]) -> None:
    client.connect(settings.MQTT_BROKER_HOST, settings.MQTT_BROKER_PORT, keepalive=60)
    for topic in topics:
        if isinstance(topic, str) and topic.strip():
            client.subscribe(topic.strip())

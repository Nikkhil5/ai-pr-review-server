import os
from slack_sdk import WebClient
from slack_sdk.errors import SlackApiError

SLACK_BOT_TOKEN = os.getenv("SLACK_BOT_TOKEN")
SLACK_CHANNEL = os.getenv("SLACK_CHANNEL", "ai-pr-reviews")

client = WebClient(token=SLACK_BOT_TOKEN)

def send_slack_message(text):
    try:
        response = client.chat_postMessage(
            channel=SLACK_CHANNEL,
            text=text
        )
        print("Slack message sent:", response["ts"])
    except SlackApiError as e:
        print(f"Slack API Error: {e.response['error']}")

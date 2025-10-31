#!/usr/bin/env python
# filepath: /workspaces/quickstart/python/src/webhook.py
"""
Webhook handler for Deck events
"""
import logging
import json
from deck import deck

logger = logging.getLogger(__name__)

class WebhookHandler:
    def __init__(self):
        self.database = {}
    
    def persist(self, data):
        """Persist data to the in-memory database."""
        self.database.update(data)
        print(f"✓ Updated database: {self.database}")
    
    def handle_webhook(self, request_data):
        """Handle webhook events from Deck."""
        logger.info(f"Webhook received: {json.dumps(request_data, indent=2)}")

        output = request_data.get("output", {})
        webhook_code = request_data.get("webhook_code")

        logger.info(f"Webhook code: {webhook_code}")
        logger.info(f"Output: {json.dumps(output, indent=2)}")

        if webhook_code == "ConnectionCreated":
            public_token = request_data.get("public_token")
            logger.info(f"Connection created with public_token: {public_token}")
            logger.info("DEMO MODE: Using public_token as access_token for demonstration purposes")
            logger.warning("NOTE: In production, you should receive an EnsureConnection webhook with the real access_token")
            # TEMPORARY WORKAROUND: For demo purposes, we'll use the public_token
            # In production, this should come from the EnsureConnection webhook
            self.persist({"access_token": public_token, "demo_mode": True})

        elif webhook_code == "EnsureConnection":
            access_token = output.get("access_token")
            logger.info(f"Access token found: {access_token}")
            if access_token:
                self.persist({"access_token": access_token})
                logger.info("Access token stored successfully!")

        elif webhook_code == "FetchPaymentMethods":
            payment_methods = output.get("payment_methods")
            if payment_methods:
                self.persist({"payment_methods": payment_methods})

        logger.info(f"Current database state: {self.database}")
        return "Webhook received"

# Create a global instance
webhook_handler = WebhookHandler()

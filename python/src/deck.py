#!/usr/bin/env python
# filepath: /workspaces/quickstart/python/src/deck.py
import os
import json
import logging
import requests
from typing import Dict, Any, Optional
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

logger = logging.getLogger(__name__)

class Deck:
    """Python client for the Deck API."""

    def __init__(self):
        self._api = "https://sandbox.deck.co/api/v1"
        self.client_id = os.getenv("DECK_CLIENT_ID")
        self.secret = os.getenv("DECK_SECRET")

        if not self.client_id or not self.secret:
            logger.warning("DECK_CLIENT_ID or DECK_SECRET environment variables are not set")
    
    def _post(self, endpoint: str, body_json: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        """
        Make a POST request to the Deck API.

        Args:
            endpoint: API endpoint path
            body_json: Request body as a dictionary

        Returns:
            API response as a dictionary
        """
        if body_json is None:
            body_json = {}

        headers = {
            "x-deck-client-id": self.client_id,
            "x-deck-secret": self.secret,
            "Content-Type": "application/json"
        }

        response = None
        try:
            logger.info(f"Sending request to: {self._api}/{endpoint}")
            logger.info(f"Request body: {json.dumps(body_json, indent=2)}")

            response = requests.post(
                f"{self._api}/{endpoint}",
                headers=headers,
                json=body_json
            )

            logger.info(f"Deck API response: {response.status_code} {response.reason}")
            logger.info(f"Response body: {response.text}")

            response.raise_for_status()  # Raise an exception for 4XX/5XX responses
            return response.json()

        except requests.exceptions.RequestException as e:
            logger.error(f"Deck API error: {str(e)}")
            if response is not None:
                logger.error(f"Response body: {response.text}")
            raise
    
    def create_widget_token(self) -> Dict[str, Any]:
        """Create a link token for the Deck widget."""
        return self._post("link/token/create", {
            "source_ids": ["9c8ed0ae-bc8c-41c9-8468-8ebadb4924e4"],  # ADP
            "products": ["directory", "payments", "payroll"]  # Enable all available products
        })
    
    def submit_job(self, job_code: str, input_data: Dict[str, Any]) -> Dict[str, Any]:
        """Submit a job to Deck."""
        return self._post("jobs/submit", {
            "job_code": job_code,
            "input": input_data
        })

    def exchange_public_token(self, public_token: str) -> Dict[str, Any]:
        """Exchange a public token for an access token."""
        return self._post("link/token/exchange", {
            "public_token": public_token
        })

# Create a singleton instance
deck = Deck()

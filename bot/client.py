from binance.client import Client
import logging

class BinanceClient:

    def __init__(self, api_key, api_secret):
        self.client = Client(api_key, api_secret, testnet=True)

    def place_order(self, **params):
        try:
            logging.info(f"Order request: {params}")
            response = self.client.futures_create_order(**params)
            logging.info(f"Order response: {response}")
            return response

        except Exception as e:
            logging.error(f"Error: {str(e)}")
            raise e
import logging
from binance.exceptions import BinanceAPIException, BinanceOrderException

logger = logging.getLogger(__name__)

class OrderManager:
    def __init__(self, client):
        self.client = client

    def place_order(self, symbol, side, order_type, quantity, price=None):
        try:
            logger.info(f"Placing order: {symbol}, {side}, {order_type}, {quantity}, {price}")

            if order_type == "MARKET":
                order = self.client.futures_create_order(
                    symbol=symbol,
                    side=side,
                    type="MARKET",
                    quantity=quantity
                )

            elif order_type == "LIMIT":
                order = self.client.futures_create_order(
                    symbol=symbol,
                    side=side,
                    type="LIMIT",
                    quantity=quantity,
                    price=price,
                    timeInForce="GTC"
                )

            logger.info(f"Order response: {order}")
            return order

        except BinanceAPIException as e:
            logger.error(f"Binance API error: {e}")
            raise

        except BinanceOrderException as e:
            logger.error(f"Order error: {e}")
            raise

        except Exception as e:
            logger.error(f"Unexpected error: {e}")
            raise
from bot.client import get_client
from bot.logging_config import logger


def place_order(symbol, side, order_type, quantity, price=None):

    client = get_client()

    try:
        logger.info(
            f"Placing order | symbol={symbol} side={side} type={order_type} quantity={quantity} price={price}"
        )

        if order_type == "MARKET":
            order = client.futures_create_order(
                symbol=symbol,
                side=side,
                type="MARKET",
                quantity=quantity
            )

        elif order_type == "LIMIT":
            order = client.futures_create_order(
                symbol=symbol,
                side=side,
                type="LIMIT",
                quantity=quantity,
                price=price,
                timeInForce="GTC"
            )

        logger.info(f"Order response: {order}")

        return order

    except Exception as e:
        logger.error(f"Order placement failed: {str(e)}")
        raise
import argparse
from bot.client import BinanceClient
from bot.logging_config import setup_logging

setup_logging()

#  API Keys 
API_KEY = "your_api_key"
API_SECRET = "your_api_secret"

print("Running NEW BinanceClient")

client = BinanceClient(API_KEY, API_SECRET)

#  CLI setup
parser = argparse.ArgumentParser(description="Trading Bot")

parser.add_argument("--symbol", required=True)
parser.add_argument("--side", required=True, choices=["BUY", "SELL"])
parser.add_argument("--type", required=True, choices=["MARKET", "LIMIT"])
parser.add_argument("--quantity", required=True, type=float)
parser.add_argument("--price", type=float)

args = parser.parse_args()

#  Input validation
if args.type == "LIMIT" and args.price is None:
    print(" Price required for LIMIT order")
    exit()

#  Order params
order_params = {
    "symbol": args.symbol,
    "side": args.side,
    "type": args.type,
    "quantity": args.quantity,
}

if args.type == "LIMIT":
    order_params["price"] = args.price
    order_params["timeInForce"] = "GTC"

# Place order
try:
    response = client.place_order(**order_params)

    print("\ Order Placed Successfully")
    print("Order ID:", response.get("orderId"))
    print("Status:", response.get("status"))
    print("Executed Qty:", response.get("executedQty"))

except Exception as e:
    print(" Order Failed:", str(e))
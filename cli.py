import argparse
from bot.orders import place_order
from bot.validators import validate_inputs
from bot.logging_config import setup_logging

# logging start
setup_logging()

# parser create
parser = argparse.ArgumentParser(description="Binance Futures Trading Bot")

# arguments define
parser.add_argument("--symbol", required=True, help="Trading pair (e.g., BTCUSDT)")
parser.add_argument("--side", required=True, help="BUY or SELL")
parser.add_argument("--type", required=True, help="MARKET or LIMIT")
parser.add_argument("--quantity", type=float, required=True, help="Order quantity")
parser.add_argument("--price", type=float, help="Required for LIMIT orders")

# parse inputs
args = parser.parse_args()

try:
    # validate inputs
    validate_inputs(
        args.symbol,
        args.side,
        args.type,
        args.quantity,
        args.price
    )

    # print order summary
    print("\n📌 Order Summary:")
    print(f"Symbol   : {args.symbol}")
    print(f"Side     : {args.side}")
    print(f"Type     : {args.type}")
    print(f"Quantity : {args.quantity}")
    print(f"Price    : {args.price}")

    # place order
    order = place_order(
        args.symbol,
        args.side,
        args.type,
        args.quantity,
        args.price
    )

    # print response
    print("\n✅ Order Response:")
    print(f"Order ID      : {order.get('orderId')}")
    print(f"Status        : {order.get('status')}")
    print(f"Executed Qty  : {order.get('executedQty')}")

except Exception as e:
    print("\n❌ Error:", str(e))
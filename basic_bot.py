
from binance.client import Client
from binance.enums import *
import logging

# === CONFIG ===
API_KEY = "ff1cd9438ff0353d4d7989f76c4f5eb2f8d579633a75a3a1d75c273cbd753877"       # Replace with your Testnet API Key
API_SECRET = "701f64f25d394ff87c4f90599f43c32280b3c4409f28bbd28f6a123038d8d354" # Replace with your Testnet API Secret

# Create logger
logging.basicConfig(filename="bot.log", level=logging.INFO, 
                    format="%(asctime)s - %(levelname)s - %(message)s")

# Initialize Binance client (Testnet mode)
client = Client(API_KEY, API_SECRET, testnet=True)

print("Connected to Binance Testnet Futures")

# Function to place a test order
def place_order(symbol, side, quantity, order_type=ORDER_TYPE_MARKET):
    try:
        order = client.futures_create_order(
            symbol=symbol,
            side=side,
            type=order_type,
            quantity=quantity
        )
        logging.info(f"Order placed: {order}")
        print(order)
    except Exception as e:
        logging.error(f"Error placing order: {e}")
        print(f"Error placing order: {e}")

# Example: Place a market BUY order for 0.01 BTCUSDT
place_order("BTCUSDT", SIDE_BUY, 0.01)

# Check account balance
balance = client.futures_account_balance()
print(balance)
logging.info(f"Account balance: {balance}")

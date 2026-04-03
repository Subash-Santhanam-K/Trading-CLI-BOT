"""
UI/UX formatting tools for the CLI.
Methods to print outputs cleanly via tables or formatted text.
"""
import typer
from datetime import datetime
import time

def print_welcome() -> None:
    """Prints the welcoming header."""
    typer.echo()
    typer.secho("🚀 Welcome to PrimeTrade CLI Bot", fg=typer.colors.CYAN, bold=True)
    typer.secho("━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━", fg=typer.colors.CYAN)
    typer.secho("Trade crypto on Binance Futures", fg=typer.colors.WHITE)
    typer.echo()
    typer.secho("🧪 Mode: MOCK (Simulated Execution)\n", fg=typer.colors.MAGENTA)

def print_order_summary(symbol: str, side: str, order_type: str, quantity: float, price: float = None) -> None:
    """Prints a formatted table of the intended order."""
    typer.echo()
    typer.secho("━━━━━━━━━━ ORDER SUMMARY ━━━━━━━━━━", fg=typer.colors.CYAN, bold=True)
    typer.echo()
    typer.echo(f"Symbol     : {symbol}")
    typer.echo(f"Side       : {side}")
    typer.echo(f"Type       : {order_type}")
    typer.echo(f"Quantity   : {quantity}")
    if order_type == "LIMIT" and price is not None:
        typer.echo(f"Price      : {price}")
    typer.echo()
    typer.secho("━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━", fg=typer.colors.CYAN, bold=True)
    typer.echo()

def print_processing() -> None:
    """Prints staged feedback for processing the order."""
    typer.echo()
    typer.secho("📡 Connecting to Binance Futures...", fg=typer.colors.CYAN)
    time.sleep(0.5)
    typer.secho("⏳ Processing order...\n", fg=typer.colors.YELLOW)
    time.sleep(0.5)

def print_success(response: dict) -> None:
    """Prints a standardized success message to the console with beautiful formatting."""
    typer.secho("━━━━━━━━━━ ✅ ORDER EXECUTED ━━━━━━━━━━", fg=typer.colors.GREEN, bold=True)
    typer.echo()
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    typer.echo(f"🕒 Time         : {timestamp}")
    typer.echo(f"🆔 Order ID     : {response.get('orderId', response.get('id', 'N/A'))}")
    typer.echo(f"📊 Status       : {response.get('status', 'FILLED')}")
    typer.echo(f"📦 Executed Qty : {response.get('executedQty', response.get('origQty', 'N/A'))}")
    
    price_val = response.get('avgPrice', response.get('price', 'N/A'))
    typer.echo(f"💰 Avg Price    : {price_val}")
    typer.echo()
    typer.secho("━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━", fg=typer.colors.GREEN, bold=True)
    typer.echo()

def print_error(message: str) -> None:
    """Prints a standardized error message to the console."""
    typer.echo()
    typer.secho("━━━━━━━━━━ ❌ ERROR ━━━━━━━━━━", fg=typer.colors.RED, bold=True)
    typer.echo(message)
    typer.secho("━━━━━━━━━━━━━━━━━━━━━━━━━━━━━", fg=typer.colors.RED, bold=True)
    typer.echo()

def print_info(message: str) -> None:
    """Prints informational data to the console."""
    typer.secho(f"ℹ️  INFO | {message}", fg=typer.colors.CYAN)

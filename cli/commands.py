"""
CLI command definitions.
Defines explicit functions for different operations.
Does NOT perform business logic, only handles argument mapping to Services.
"""
import typer
from typing import Optional
from services.order_service import execute_order
from bot.exceptions import TradingBotException, ValidationError, APIError, NetworkError
from cli.display import print_welcome, print_order_summary, print_success, print_error, print_processing

# Initialize command router
app = typer.Typer(help="Binance Futures CLI Bot", add_completion=False)

def get_symbol() -> str:
    while True:
        symbol = typer.prompt("Enter symbol (e.g., BTCUSDT)", default="BTCUSDT").strip().upper()
        if symbol:
            return symbol
        print_error("Symbol cannot be empty.")

def get_side() -> str:
    while True:
        side = typer.prompt("Enter side (BUY/SELL)").strip().upper()
        if side in ["BUY", "SELL"]:
            return side
        print_error("Invalid side. Must be BUY or SELL.")

def get_order_type() -> str:
    while True:
        order_type = typer.prompt("Enter order type (MARKET/LIMIT)", default="MARKET").strip().upper()
        if order_type in ["MARKET", "LIMIT"]:
            return order_type
        print_error("Invalid type. Must be MARKET or LIMIT.")

def get_quantity() -> float:
    while True:
        try:
            quantity_str = typer.prompt("Enter quantity")
            quantity = float(quantity_str)
            if quantity > 0:
                return quantity
            print_error("Quantity must be greater than 0.")
        except ValueError:
            print_error("Invalid quantity. Must be a number.")

def get_price() -> float:
    while True:
        try:
            price_str = typer.prompt("Enter price")
            price = float(price_str)
            if price > 0:
                return price
            print_error("Price must be greater than 0.")
        except ValueError:
            print_error("Invalid price. Must be a number.")

def get_menu_choice() -> str:
    typer.echo()
    typer.secho("1. Place Order", fg=typer.colors.CYAN, bold=True)
    typer.secho("2. Exit\n", fg=typer.colors.CYAN, bold=True)
    while True:
        choice = typer.prompt("Enter choice [1/2]").strip()
        if choice in ["1", "2"]:
            return choice
        print_error("Invalid choice. Please enter 1 or 2")

@app.callback(invoke_without_command=True)
def main(ctx: typer.Context):
    """
    Interactive Trading Bot Terminal
    """
    if ctx.invoked_subcommand is not None:
        return
        
    print_welcome()
    
    choice = get_menu_choice()
    if choice == "2":
        typer.echo()
        typer.secho("👋 Exiting PrimeTrade CLI Bot. Goodbye!", fg=typer.colors.GREEN)
        raise typer.Exit()
        
    typer.echo()
    symbol = get_symbol()
    side = get_side()
    order_type = get_order_type()
    quantity = get_quantity()
    
    price = None
    if order_type == "LIMIT":
        price = get_price()
        
    print_order_summary(symbol, side, order_type, quantity, price)
    
    confirm = typer.confirm("⚡ Confirm Order?")
    if not confirm:
        typer.secho("\n❌ Order cancelled.", fg=typer.colors.RED)
        return
        
    print_processing()
    
    try:
        response = execute_order(
            symbol=symbol,
            side=side,
            order_type=order_type,
            quantity=quantity,
            price=price
        )
        print_success(response)
    except ValidationError as e:
        print_error(f"Validation Error: {e.message}")
    except (APIError, NetworkError, TradingBotException) as e:
        print_error(f"Execution Error: {e.message}")
    except Exception as e:
        print_error(f"Unexpected panic: {str(e)}")

"""
CLI entry point configuration.
Delegates execution to the Typer application in commands.py.
"""
from cli.commands import app

def main():
    """Entry point wrapper invoked by run.py."""
    app()

if __name__ == "__main__":
    main()

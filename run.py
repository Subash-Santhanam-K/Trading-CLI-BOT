"""
Entry script executing the entire application cleanly.
"""
import sys
from cli.main import main as cli_main

if __name__ == "__main__":
    try:
        cli_main()
    except KeyboardInterrupt:
        import typer
        print()
        typer.secho("❌ Operation cancelled by user. Terminating bot.", fg=typer.colors.RED)
        sys.exit(0)

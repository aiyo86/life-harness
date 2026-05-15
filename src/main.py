"""
Main entry point for Life Harness System.
"""

from src.interfaces.cli import app, cli

__all__ = ["app", "cli"]

if __name__ == "__main__":
    cli()

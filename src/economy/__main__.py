"""The command: python -m economy show-start ECONOMY_FILE [--settings FILE]"""

import argparse
import sys

from economy.report import start_report
from economy.settings import Settings
from economy.setup.reading import BadFile, read_economy, read_settings
from economy.setup.start import StartRefused, calculate_start


def main(arguments: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="python -m economy", description="A small, invented economy.")
    commands = parser.add_subparsers(dest="command", required=True)
    show = commands.add_parser("show-start", help="calculate and print the start of an economy; no month is run")
    show.add_argument("economy", help="the economy file, for example examples/core/economy.yaml")
    show.add_argument("--settings", help="a file with other settings, for example examples/core/settings.yaml")
    chosen = parser.parse_args(arguments)
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8")  # so that names in any letters can go into a file on Windows too
    try:
        economy = read_economy(chosen.economy)
        settings = read_settings(chosen.settings) if chosen.settings else Settings()
        start = calculate_start(economy, settings)
    except BadFile as error:
        print(f"The file was not accepted.\n{error}", file=sys.stderr)
        return 2
    except StartRefused as error:
        print(f"{chosen.economy}: this economy has no start in which nothing moves.\n{error}", file=sys.stderr)
        return 2
    print(start_report(economy, settings, start), end="")
    return 0


if __name__ == "__main__":
    sys.exit(main())

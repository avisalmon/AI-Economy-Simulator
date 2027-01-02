"""The command: python -m economy show-start|show-month ECONOMY_FILE [--settings FILE]"""

import argparse
import sys

from economy.engine import MonthStopped, open_state, run_month
from economy.report import month_report, start_report
from economy.settings import Settings
from economy.setup.reading import BadFile, read_economy, read_settings
from economy.setup.start import StartRefused, calculate_start


def main(arguments: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="python -m economy", description="A small, invented economy.")
    commands = parser.add_subparsers(dest="command", required=True)
    for name, text in (
        ("show-start", "calculate and print the start of an economy; no month is run"),
        ("show-month", "run one month with no change, and print what each group received and paid"),
    ):
        show = commands.add_parser(name, help=text)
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
        if chosen.command == "show-month":
            report = month_report(settings, run_month(open_state(economy, settings, start)))
        else:
            report = start_report(economy, settings, start)
    except BadFile as error:
        print(f"The file was not accepted.\n{error}", file=sys.stderr)
        return 2
    except StartRefused as error:
        files = chosen.economy + (f" with {chosen.settings}" if chosen.settings else "")
        print(f"{files}: this economy has no start in which nothing moves.\n{error}", file=sys.stderr)
        return 2
    except MonthStopped as error:
        print(error, file=sys.stderr)
        return 3
    print(report, end="")
    return 0


if __name__ == "__main__":
    sys.exit(main())

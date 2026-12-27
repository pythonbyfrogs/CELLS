
import argparse
from .features.clean import cleaner
from .features.editor import editor
from .features.list_spread import list_spread
from .features.lookup_spread import lookup_spread
from .features.reader import reader


def main():
    # Program setup
    parser = argparse.ArgumentParser(
        description="""
        == Clean, Edit, List, Lookup Spreadsheets - CELLS ==

        How does CELLS work?

        CELLS asks for a spreadsheet path and provides
        tools to clean, edit, visualize and analyze data.

        Commands:

        read        Read a spreadsheet
        list        Visualize and filter data
        lookup      Analyze and group data
        edit        Modify rows, columns and values
        clean       Clean and export a spreadsheet

        GitHub:
        https://github.com/pythonbyfrogs/CELLS
        """,
    formatter_class=argparse.RawDescriptionHelpFormatter
)

    subparsers = parser.add_subparsers(dest="command")

    subparsers.add_parser("read", help="Read a spreadsheet")
    subparsers.add_parser("list", help="Visualize and filter data")
    subparsers.add_parser("lookup", help="Analyze spreadsheet data")
    subparsers.add_parser("edit", help="Edit spreadsheet data")
    subparsers.add_parser("clean", help="Clean a spreadsheet")

    args = parser.parse_args()

    commands = {
        "read": reader,
        "list": list_spread,
        "lookup": lookup_spread,
        "edit": editor,
        "clean": cleaner
    }

    if args.command is None:
        parser.print_help()
    else:
        commands[args.command]()

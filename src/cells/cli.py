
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

    commands = {
        "read": ("Read a spreadsheet", reader),
        "list": ("Visualize and filter data", list_spread),
        "lookup": ("Analyze spreadsheet data", lookup_spread),
        "edit": ("Edit spreadsheet data", editor),
        "clean": ("Clean a spreadsheet", cleaner)
    }

    for name, (description, _) in commands.items():
        subparser = subparsers.add_parser(name, help=description)
        subparser.add_argument(
            "file",
            nargs="?",
            help="Path to the spreadsheet"
        )

    args = parser.parse_args()

    if args.command is None:
        parser.print_help()
    else:
        commands[args.command][1](args.file)
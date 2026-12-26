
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
            
            # How does CELLS works?

            CELLS asks you for the spreadsheet path, after, the magic starts,
            it can clean, filter or edit your spreadsheet.
            
            Perfect for analyzis and clean spreadesheets. :)

            
            # These are common CELLS commands used in various situations:

            Read, list or filter:
                read        Read your spreadsheet
                list        Visualize and filter
                lookup      Filter and analyzis
                
            Editing and cleaning:
                edit        Rename, remove and edit collumns and rows
                clean       Clean and format spreadsheet

            
            Please read project's README.md:
            https://github.com/pythonbyfrogs/CELLS

""",
    formatter_class=argparse.RawDescriptionHelpFormatter
)

    subparsers = parser.add_subparsers(dest="command")

    clean_parser = subparsers.add_parser("clean")
    edit_parser = subparsers.add_parser("edit")
    list_parser = subparsers.add_parser("list")
    lookup_parser = subparsers.add_parser("lookup")
    read_parser = subparsers.add_parser("read")

    # Parse arguments
    args = parser.parse_args()

# Execute
    if args.command is None:
        parser.print_help()
    elif args.command == "clean":
        cleaner()
    elif args.command == "edit":
        editor()
    elif args.command == "list":
        list_spread()
    elif args.command == "lookup":
        lookup_spread()
    elif args.command == "read":
        reader()

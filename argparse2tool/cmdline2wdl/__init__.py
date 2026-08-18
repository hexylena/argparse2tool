import logging
import os
import re
import sys
from argparse2tool import load_argparse
from jinja2 import Environment, FileSystemLoader
from argparse2tool import __version__

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class Arg2WDLParser:
    def __init__(self):
        ap = load_argparse()  # avoid circular imports
        help_text = (
            "argparse2tool forms Galaxy XML, CWL, and WDL tools from Python scripts.\n"
            "You are currently using the WDL invocation which may have different options from the CWL invocation."
        )
        arg2tool_parser = ap.ArgumentParser(
            prog=sys.argv[0], description=help_text,
            formatter_class=ap.RawDescriptionHelpFormatter, add_help=False
        )

        arg2tool_parser.add_argument('--help', help='Show this help message and exit', action='help')
        self.parser = arg2tool_parser

    def process_arguments(self):
        self.parser.add_argument('--generate_wdl_tool', action='store_true')
        self.parser.add_argument('--command', action='store', default="")
        return vars(self.parser.parse_args())

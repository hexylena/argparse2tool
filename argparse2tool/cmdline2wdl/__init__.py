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

class Param:
    def __init__(self, id, type, position=None, description=None, default=None, prefix=None, optional=False, items_type=None, **kwargs):
        self.id = id
        self.position = position
        self.type = type
        self.default = default
        self.prefix = prefix
        self.optional = optional
        self.items_type = items_type
        if description:
            self.description = description.replace(':', ' -') \
                .replace('\n', ' ')  # `:` is a special character and must be replaced with smth
            self.description = re.sub(r'\s{2,}', ' ', self.description)
        else:
            self.description = None
        if self.type == 'enum':
            self.choices = list(kwargs.pop('choices', []))



class WDLTool(object):
    help = None

    def __init__(self, name, title, version, description, exe, interpreter=None):
        self.name = name
        self.title = title
        self.version = version
        self.description = description.replace('\n', '\n  ') if description else None
        self.exe = exe
        self.interpreter = interpreter

        self.env = Environment(
            loader=FileSystemLoader(os.path.abspath(os.path.join(os.path.dirname(__file__), 'templates'))),
            trim_blocks=True,
            lstrip_blocks=True)
        self.inputs = []
        self.outputs = []

    def export(self):
        main_template = self.env.get_template('wdltool.j2')
        # inputs = inputs_template.render(tool=self, basecommand=self.basecommands)
        # if self.output_file:
        #     with open(self.output_file) as f:
        #         outputs = f.read()
        # else:
        #     outputs = outputs_template.render(tool=self)
        return main_template.render(
                name = self.name.replace('.py', ''),
                tool=self,
                                    version=__version__,
                                    )
                                    # inputs=inputs,
                                    # outputs=outputs)

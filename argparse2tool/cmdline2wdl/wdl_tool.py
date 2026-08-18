import logging
from dataclasses import dataclass
import os
import re
import sys
from jinja2 import Environment, FileSystemLoader
from argparse2tool import __version__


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

    def __repr__(self):
        return f'{self.id=} {self.id=} {self.position=} {self.type=} {self.default=} {self.prefix=} {self.optional=} {self.items_type=}'

class OutputParam(Param):
    pass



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

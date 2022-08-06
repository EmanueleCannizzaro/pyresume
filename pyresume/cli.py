# -*- coding: utf-8 -*-

"""cli.validation
----------------------------------

Validation functions for CLI.

"""

import click
from jinja2 import Environment, PackageLoader
import os
import yaml

import pyresume


class Resume():

    def __init__(self, name:str=None):
        self.name = name

    def render(self, path:str, templates:list)->str:

        """Generate LaTeX output.

        Using the resume data contained within the given yaml files, generate LaTeX
        output on stdout. Note that resume data in successive yaml files overrides
        that specified in earlier files.
        """

        if not templates:
            raise ValueError("Please provide at least a template.")

        data = {}
        #for path in paths:
        with open(path, "r") as f:
            data = yaml.load(f, yaml.SafeLoader)
        #data.update(data)

        env = Environment(
            block_start_string = '\BLOCK{',
            block_end_string = '}',
            variable_start_string = '\VAR{',
            variable_end_string = '}',
            comment_start_string = '\#{',
            comment_end_string = '}',
            #line_statement_prefix = '%-',
            #line_comment_prefix = '%#',
            autoescape = False,
            trim_blocks=True,
            lstrip_blocks=True,
            loader=PackageLoader("pyresume", "templates"),
        )

        for template in templates:
            #twentysecondscv, fortysecondscv, sidebarleft, standard
            tbasename = f"{template}.tpl.tex"
            print(pyresume.__file__)
            tfilename = os.path.join(os.path.dirname(pyresume.__file__), "templates", tbasename)
            print(tfilename)
            if os.path.exists(tfilename):
                t = env.get_template(tbasename)

                ofilename = f"{self.name}_{template}.tex"
                with open(ofilename, 'w') as f:
                    s = t.render(**data)
                    f.write(s)
            else:
                print(f"The template {tfilename} does NOT exist.")

def validate_yaml_path(ctx, param, value):
    if not value:
        raise click.BadParameter("Must provide one yaml path.")
    return value

def validate_tex_templates(ctx, param, value):
    if not value:
        raise click.BadParameter("Must provide at least one tex template.")
    return value

@click.group()
def main():
    """Console script for pyresume."""
    pass


@main.group()
def create():
    """Create a resume of the specified type. The type is either "tex" by
    default or whatever is specified as the next subcommand.
    """
    pass


@create.command()
@click.argument(
    "yaml_path",
    nargs=1,
    callback=validate_yaml_path,
    type=click.Path(
        exists=True, file_okay=True, dir_okay=False, readable=True, resolve_path=True
    ),
)

@click.argument(
    "tex_templates",
    nargs=-1,
    callback=validate_tex_templates,
    #type=click.Path(
    #    exists=False, file_okay=False, dir_okay=False, readable=False, resolve_path=False
    #),
)

def tex(yaml_path, tex_templates):
    r = Resume()
    r.name = os.path.splitext(os.path.basename(yaml_path))[0]
    #latex_string =
    r.render(yaml_path, tex_templates)
    #click.echo(latex_string)


if __name__ == "__main__":
    main()

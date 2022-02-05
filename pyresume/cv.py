

from babel.support import Translations
from faker import Faker
from glob import glob
#import jinja2
from jinja2 import Environment, FileSystemLoader #, Template
import json
import os
import pdfkit
from shutil import rmtree
from subprocess import run, DEVNULL
import sys
import yaml


#from os.path import dirname, abspath, basename, join
#from os import makedirs

class CV:
    TEMPLATE_FILE = "cv_en.html"
    DATA_FILE = "data/data.yml"
    OUTPUT_HTML = "output/output.html"
    OUTPUT_PATH = "output/output.pdf"
    BASE_PATH = dirname(abspath(__file__))
    DIST_DIR  = 'dist'
    DIST_PATH = join(BASE_PATH, DIST_DIR)
    LOCALE_PATH = join(BASE_PATH, 'common', 'locale')
    LOCALES     = ['en_GB', 'fr_FR']

    original_latex = {
        "{": "«", 
        "}": "»"
    }
    original_jinja = {
        "≤": "{", 
        "≥": "}", 
        "|": "%"
    }

    def __init__(self):
        self.fake = Faker()


    def clean(self):
        rmtree(DIST_PATH, ignore_errors=True)
        for locale in LOCALES:
            for mo_path in glob(join(LOCALE_PATH, locale, 'LC_MESSAGES', '*.mo')):
                try:
                    unlink(mo_path)
                except:
                    pass

    def extract(self):
        cmd = ['pybabel', 'extract', '--no-wrap',
            '-F', join(LOCALE_PATH, 'babel.ini'),
            '-o', POT_PATH,
            BASE_PATH]
        if run(cmd, stdout=DEVNULL, stderr=DEVNULL).returncode != 0:
            print("Could not extract translatables.", file=sys.stderr)
            return 1

        for locale in LOCALES:
            po_path = join(LOCALE_PATH, locale, 'LC_MESSAGES', 'messages.po')
            
            cmd = ['pybabel', 'update' if isfile(po_path) else 'init',
                '-i', POT_PATH, '-d', LOCALE_PATH, '-l', locale]
            if run(cmd, stdout=DEVNULL, stderr=DEVNULL).returncode != 0:
                print("Could not generate the %s catalog." % locale)
                return 1
        
        print("Translatables extracted to %s, see catalogs in %s" % (POT_PATH,
                                                                    LOCALE_PATH))
        return 0


    def get_data(self):
        with open(self.DATA_FILE, 'r') as stream:
            try:
                return yaml.safe_load(stream)
            except yaml.YAMLError as exc:
                print(exc)

    def latex_translation(self):
        return str.maketrans(self.original_latex)
    
    def reverse_latex_translation(self):
        return str.maketrans(dict(zip(self.original_latex.values(), self.original_latex.keys())))
    
    def jina_translation(self):
        return str.maketrans(self.original_jinja)
    
    def reverse_jinja_translation(self):
        return str.maketrans(dict(zip(original_jinja.values(), original_jinja.keys())))    

    def render(self):
        with open('jinja_md_template.md','r') as f:
            md_template = f.read()
            md_environment = Environment().from_string(md_template)
            print(md_environment.render(section=cv_data['sections']))

        context = dict(items=[self.fake.catch_phrase() for _ in range(3)])
        template = Template(
            """Example list in Jinja2
        {%- for item in items %}
            - {{ item }}
        {%- endfor %}
        """
        )
        t = template.translate(latex_translation).translate(jina_translation).translate(reverse_latex_translation).render(**context)

    def build(self):
        # Create a Jinja2 environment. This is where the Jinja2 syntax is redefined.
        # Note that we're going a little further than just {% here and eliminating a
        # few other conflicts.
        env = Environment(
            block_start_string='\JINJA{',
            block_end_string='}',
            variable_start_string='\JINJAVAR{',
            variable_end_string='}',
            comment_start_string='\#{',
            comment_end_string='}',
            line_statement_prefix='%%',
            line_comment_prefix='%#',
            trim_blocks=True,
            autoescape=False,
            loader=FileSystemLoader(BASE_PATH),
            extensions=['jinja2.ext.i18n',
                    'jinja2.ext.autoescape',
                    'jinja2.ext.with_']
        )

        # Create the build directory if necessary
        os.makedirs(DIST_PATH, exist_ok=True)

        for locale in LOCALES:
            cmd = ['pybabel', 'compile', '-d', LOCALE_PATH, '-l', locale]
            if run(cmd, stdout=DEVNULL, stderr=DEVNULL).returncode != 0:
                print("Could not compile the %s message catalog." % locale)
                return 1

            translations = Translations.load(LOCALE_PATH, [locale])
            env.install_gettext_translations(translations)

            for cv in ('academia', 'corporate'):
                template = env.get_template('%s/%s.tex.j2' % (cv, cv))
                rendered = template.render()

                base_output_path = "%s_%s" % (cv, locale)
                base_tex_output_path = base_output_path + '.tex'
                base_pdf_output_path = base_output_path + '.pdf'
                tex_output_path = join(DIST_PATH, base_tex_output_path)
                pdf_output_path = join(DIST_PATH, base_pdf_output_path)
                
                with open(tex_output_path, 'w') as output:
                    output.write(rendered)
                
                try:
                    unlink(pdf_output_path)
                except:
                    pass
            
                cmd = ['lualatex', '-interaction', 'nonstopmode',
                    base_tex_output_path]
                run(cmd, cwd=DIST_PATH, stdout=DEVNULL, stderr=DEVNULL)
            
                try:
                    pdfst = stat(pdf_output_path)
                    if pdfst.st_size <= 0:
                        print("%s: an empty PDF was produced" % cv)
                        return 1
                except (FileNotFoundError, PermissionError):
                    print("%s: no PDF generated" % cv)
                    return 1

        print("Build complete.")
        return 0

    def to_pdf(self):
        _generate_html_output()
        options = {
            'dpi': 500,
            'page-size': 'A4',
            'margin-top': '0.25in',
            'margin-right': '0.25in',
            'margin-bottom': '0.25in',
            'margin-left': '0.25in',
            'encoding': "UTF-8",
            'custom-header' : [
                ('Accept-Encoding', 'gzip')
            ],
            'no-outline': None,
        }
        pdfkit.from_file(input=OUTPUT_HTML,
                        output_path=OUTPUT_PATH, 
                        options=options)
    
    @staticmethod
    def get_template(self):
        template_loader = jinja2.FileSystemLoader(searchpath="templates")
        template_env = jinja2.Environment(loader=template_loader)
        return template_env.get_template(TEMPLATE_FILE)

    def to_html(elf):
        data = _get_data()
        template = _get_template()
        output_text = template.render(**data)
        with open(OUTPUT_HTML, 'w') as ofile:
            ofile.write(output_text)


def main():
    cv = CV()
    cv.render()
    #cv.build()
    cv.to_pdf(filename)

if __name__ == "__main__":
    main()

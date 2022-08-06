#!/usr/bin/env python
# -*- coding: utf-8 -*-

import re
from setuptools import find_packages, setup

with open('README.rst') as f:
    readme = f.read()

with open('HISTORY.rst') as history_file:
    history = history_file.read()

with open("pyresume/__init__.py") as f:
    version = re.search(r'__version__ = "(.*?)"', f.read()).group(1)

requirements = [
    'Click>=6.0',
    'pyyaml',
    #'PyYAML==3.12',
    'jinja2',
    #'jinja2==2.10.1',
]

test_requirements = [
    # TODO: put package test requirements here
]

setup(
    name='pyresume',
    version='version',
    description="Populate a predefined LaTeX template with contents defined in YAML to build your resume.",
    long_description=readme + '\n\n' + history,
    long_description_content_type="text/markdown",
    author="Emanuele Cannizzaro",
    author_email='Emanuele.Cannizzaro@gmail.com',
    url='https://github.com/emanuelecannizzaro/pyresume',
    packages=find_packages('pyresume'),
    package_dir={'':
                 'pyresume'},
    package_data={"pyresume": ["templates/*"]},
    include_package_data=True,
    license="GNU General Public License v3",
	#license="gpl-3.0",
    zip_safe=False,
    keywords=[
		"resume",
		"yaml",
		'pyresume'
	],
    install_requires=requirements,
    #install_requires=["click", "pyyaml", "cerberus", "jinja2", "WeasyPrint"],
    test_suite='tests',
    tests_require=test_requirements,
    #tests_require=["pytest", "pytest-cov"],
    entry_points={
        'console_scripts': [
            'pyresume=pyresume.cli:main',
            "pyresume2=pyresume.cli:cli"
        ]
    },
    python_requires=">=3",
    classifiers=[
        "Development Status :: 3 - Alpha",
        "Intended Audience :: Developers",
        "Intended Audience :: Education",
        "Intended Audience :: Information Technology",
        "License :: OSI Approved :: GNU General Public License v3 (GPLv3)",
        'Natural Language :: English',
        "Operating System :: OS Independent",
        "Programming Language :: Python",
        "Programming Language :: Python :: 3",
        'Programming Language :: Python :: 3.5',
        "Programming Language :: Python :: 3.6",
        "Programming Language :: Python :: 3.7",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
    ],
)

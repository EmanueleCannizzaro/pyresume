# Update the PO template
$ pybabel extract -F common/locale/babel.ini -o common/locale/messages.pot .

# Update the associated PO catalogs
$ pybabel update -i common/locale/messages.pot -d common/locale -l en_GB
$ pybabel update -i common/locale/messages.pot -d common/locale -l fr_FR

# ... translate new entries...

# Compile the PO catalogs
$ pybabel compile -d common/locale

# Build the CVs
$ python3 build.py

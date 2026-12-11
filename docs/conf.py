# Configuration file for the Sphinx documentation builder.
#
# For the full list of built-in configuration values, see the documentation:
# https://www.sphinx-doc.org/en/master/usage/configuration.html

# -- Project information -----------------------------------------------------

project = 'soshinki-firmware'
copyright = '2024-2026, Questar Inc'
author = 'Yasuo Tomita'
version = '0.5'
release = '0.5.0'

# -- General configuration ---------------------------------------------------

extensions = []

templates_path = ['_templates']
exclude_patterns = ['_build', '.venv', 'Thumbs.db', '.DS_Store']

root_doc = 'index'

language = 'ja'

# -- Options for HTML output -------------------------------------------------

html_theme = 'conestack'
html_title = 'soshinki-firmware documentation'
html_static_path = ['_static']

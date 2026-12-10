# Configuration file for the Sphinx documentation builder.
#
# For the full list of built-in configuration values, see the documentation:
# https://www.sphinx-doc.org/en/master/usage/configuration.html

# -- Project information -----------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#project-information
import os
import sys

# Adds the project directory to the Python PATH
sys.path.insert(0, os.path.abspath('../..'))

project = 'BankAccount Manager'
copyright = '2026, Abhimanyu'
author = 'Abhimanyu'
release = '1.0.0'

# -- General configuration ---------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#general-configuration

# Enables "automodule" use in the index.rst
extensions = [
    'sphinx.ext.autodoc',
    'sphinx.ext.intersphinx',
    'sphinx.ext.napoleon'
]

templates_path = ['_templates']
exclude_patterns = []



# -- Options for HTML output -------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#options-for-html-output

html_theme = 'sphinx_rtd_theme'
html_static_path = ['_static']

autodoc_typehints = 'signature'
autodoc_member_order = 'bysource'
autodoc_default_options = {
    'members': None,
    'special-members': '__init__, __str__',
    'undoc-members': True,
    'show-inheritance': None,
    'no-index': None,
}

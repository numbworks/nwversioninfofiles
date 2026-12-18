FROM python:3.12.5-bookworm

# MODULE DEPENDENCIES
# JUPYTER NOTEBOOK
# UNIT TESTING
RUN pip install coverage==7.6.4
RUN pip install parameterized==0.9.0
RUN wget https://github.com/jgm/pandoc/releases/download/3.4/pandoc-3.4-1-amd64.deb \
    && dpkg -i pandoc-3.4-1-amd64.deb \
    && rm -f pandoc-3.4-1-amd64.deb

# MAKEFILE
RUN pip install mypy==1.13.0
RUN pip install radon==6.0.1
RUN pip install pylint==3.3.3
RUN pip install nwpackageversions==2.0.1
RUN pip install nwcommitaverages==2.1.0
RUN pip install nwdocstringchecking==2.0.1

# NWPUBLISHERS
RUN pip install build==1.6.1 
RUN pip install twine==7.0.0

# OTHERS
RUN pip install --upgrade pip==26.0.1
RUN pip install setuptools==82.0.1
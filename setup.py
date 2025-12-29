from setuptools import setup, find_packages

setup(
    name="pystachio-lang",
    version="0.1.0",
    description="A simple toy programming language using PLY",
    author="Mohamed H. J",
    packages=find_packages(),
    install_requires=[
        "ply",
    ],
    entry_points={
        'console_scripts': [
            'pystachio=main:repl',
        ],
    },
)

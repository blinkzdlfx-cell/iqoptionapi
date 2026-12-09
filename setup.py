from setuptools import setup, find_packages

setup(
    name="iqoptionapi",
    version="0.1.0",
    description="Python client for the IQ Option API",
    author="L0k1",
    author_email="cassioms764@gmail.com",
    url="https://github.com/cassDS/iqoptionapi",
    packages=find_packages(),
    install_requires=["pylint", "requests", "websocket-client==1.8.0"],
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: GNU General Public License v2 (GPLv2)"
    ],
)

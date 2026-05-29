
from setuptools import setup, find_packages

setup(
    name="pjp_management",
    version="0.0.1",
    description="ERPNext Permanent Journey Plan Management",
    author="Your Company",
    author_email="info@example.com",
    packages=find_packages(),
    include_package_data=True,
    zip_safe=False,
    install_requires=[
        "shapely",
        "geopy"
    ],
)

from setuptools import setup, find_packages

setup(
    name="pipeforge",
    version="0.1.0",
    description="Visual CI/CD pipeline builder. Drag-and-drop GitHub Actions, GitLab CI, Jenkins pipeline creation.",
    author="nolesdev",
    author_email="hello@noles.dev",
    packages=find_packages(where="src"),
    package_dir={"": "src"},
    include_package_data=True,
    install_requires=[
        "click>=8.0.0",
        "pyyaml>=6.0",
        "jsonschema>=4.0.0",
        "flask>=2.0.0",
        "flask-cors>=3.0.0",
    ],
    entry_points={
        "console_scripts": [
            "pipeforge=pipeforge.cli:cli",
        ],
    },
)

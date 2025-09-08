# setup.py
from setuptools import setup, find_packages # [cite: 152]

setup(
    name="async-github-client-tutorial", # [cite: 154]
    version="0.1.0", # [cite: 155]
    author="Your Name", # [cite: 159]
    description="An asynchronous Python wrapper for the GitHub API.", # [cite: 160]
    packages=find_packages(), # [cite: 156]
    install_requires=[
        "aiohttp>=3.8", # [cite: 157]
    ],
    python_requires=">=3.8", # 
    classifiers=[
        "Programming Language :: Python :: 3.8",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
    ], # [cite: 164, 165, 166]
)
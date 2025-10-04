from setuptools import setup, find_packages

setup(
    name='LeWeather',
    version='0.1.0',
    packages=find_packages(),
    include_package_data=True,
    install_requires=[
        'certifi==2024.2.2',
        'charset-normalizer==3.3.2',
        'idna==3.7',
        'pillow==10.3.0',
        'python-dotenv==1.0.1',
        'requests==2.31.0',
        'tk==0.1.0',
        'urllib3==2.2.1',
    ],
    entry_points={
        'console_scripts': [
            'leweather=src.gui:main',
        ],
    },
)

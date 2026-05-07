from setuptools import setup, find_packages

setup(
    name='AirQualityMonitor',
    version='1.0.0',
    description='Real-time air quality monitoring and alert system.',
    long_description=open('README.md').read(),
    long_description_content_type='text/markdown',
    author='Your Name',
    author_email='your.email@example.com',
    url='https://github.com/yourusername/AirQualityMonitor',
    packages=find_packages(),
    python_requires='>=3.11',
    install_requires=[
        'apache-flink>=1.14',
        'pandas==2.*',
        'fastapi',
        'influxdb-client',
        'grafana-api',
        'kafka-python',
        'uvicorn',
    ],
    extras_require={
        'dev': [
            'pytest',
            'flake8',
            'black',
        ],
    },
    classifiers=[
        'Programming Language :: Python :: 3.11',
        'License :: OSI Approved :: MIT License',
        'Operating System :: OS Independent',
    ],
    entry_points={
        'console_scripts': [
            'air_quality_monitor=air_quality_monitor.main:main',
        ],
    },
    include_package_data=True,
    package_data={
        '': ['*.yaml', '*.json', '*.md'],
    },
    data_files=[('config', ['config/default_config.yaml'])],
    project_urls={
        'Bug Tracker': 'https://github.com/yourusername/AirQualityMonitor/issues',
        'Source Code': 'https://github.com/yourusername/AirQualityMonitor',
    },
)
import os
from glob import glob
from setuptools import find_packages, setup

package_name = 'turtle_move'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    # Какие файлы нам нужны для работы пакета
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        (os.path.join('share', package_name, 'launch'), # /share/turtle_move/launch
         glob(os.path.join('launch', '*.launch.py'))), # /launch/*.launch.py
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='vlad',
    maintainer_email='cayrax2013@yandex.ru',
    description='TODO: Package description',
    license='TODO: License declaration',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
            'turtle_move=turtle_move.turtle_node:main'
        ],
    },
)

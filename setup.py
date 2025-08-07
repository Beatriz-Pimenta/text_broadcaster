from glob import glob
import os
from setuptools import find_packages, setup

package_name = 'text_broadcaster'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        # Required resource marker
        ('share/ament_index/resource_index/packages', ['resource/' + package_name]),
        
        # Required package.xml
        ('share/' + package_name, ['package.xml']),
        
        # Launch files
        (os.path.join('share', package_name, 'launch'), glob('launch/*.py')),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='portatil',
    maintainer_email='portatil@todo.todo',
    description='TODO: Package description',
    license='Apache-2.0',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'publisher_node = text_broadcaster.publisher_node:main',
            'subscriber_node = text_broadcaster.subscriber_node:main',
        ],
    },
)

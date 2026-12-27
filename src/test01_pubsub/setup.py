from setuptools import find_packages, setup
import os
from glob import glob

package_name = 'test01_pubsub'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),

    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='lyh',
    maintainer_email='lyh@todo.todo',
    description='TODO: Package description',
    license='Apache-2.0',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [

            'first_pub = test01_pubsub.first_pub:main',
            'first_sub = test01_pubsub.first_sub:main',

            'action_server = test01_pubsub.action_server:main',
            'action_client = test01_pubsub.action_client:main',
        ],
    },
)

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
        # 如果有 launch 文件，可以取消下面这行的注释
        # (os.path.join('share', package_name, 'launch'), glob('launch/*.launch.py')),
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
            # 之前的发布者与订阅者
            'first_pub = test01_pubsub.first_pub:main',
            'first_sub = test01_pubsub.first_sub:main',
            # 新增的 Action 服务端与客户端
            'action_server = test01_pubsub.action_server:main',
            'action_client = test01_pubsub.action_client:main',
        ],
    },
)

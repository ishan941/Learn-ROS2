from setuptools import find_packages, setup

package_name = 'devotics_basic'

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
    maintainer='root',
    maintainer_email='root@todo.todo',
    description='TODO: Package description',
    license='Apache-2.0',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
    "console_scripts": [
        "distance_publisher = devotics_basic.distance_publisher:main",
        "distance_subscriber = devotics_basic.distance_subscriber:main",
        "logger_subscriber = devotics_basic.logger_subscriber:main",
        "safety_subscriber = devotics_basic.safety_subscriber:main",
        "led_service_server = devotics_basic.led_service_server:main",
        "display_subscriber = devotics_basic.display_subscriber:main",
        "battery_publisher = devotics_basic.battery_publisher:main",
    ],
},
)

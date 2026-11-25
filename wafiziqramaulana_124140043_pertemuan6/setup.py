from setuptools import find_packages, setup

requires = [
    'pyramid',
    'pyramid_tm',
    'pyramid_debugtoolbar',
    'waitress',
    'plaster_pastedeploy',
    'SQLAlchemy',
    'transaction',
    'zope.sqlalchemy',
    'alembic',
    'psycopg2-binary',
]

tests_require = [
    'WebTest',
    'pytest',
    'pytest-cov',
]

setup(
    name='pyramid_mahasiswa',
    version='0.0',
    description='RESTful API Mahasiswa & Matakuliah (Pyramid + PostgreSQL)',
    classifiers=[
        'Programming Language :: Python',
        'Framework :: Pyramid',
        'Topic :: Internet :: WWW/HTTP :: WSGI :: Application',
    ],
    packages=find_packages(exclude=['tests']),
    include_package_data=True,
    zip_safe=False,
    install_requires=requires,
    extras_require={'testing': tests_require},
    entry_points={
        'paste.app_factory': [
            'main = pyramid_mahasiswa:main',
        ],
        'console_scripts': [
            'initialize_pyramid_mahasiswa_db = pyramid_mahasiswa.scripts.initialize_db:main',
        ],
    },
)

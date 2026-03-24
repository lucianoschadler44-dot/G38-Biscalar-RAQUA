from setuptools import setup, find_packages
setup(
    name='g38',
    version='1.0.0',
    description='G38 Biscalar RAQUAL k-Essence Theory',
    author='Luciano A. Schadler',
    author_email='Schadler.Tech.IA@gmail.com',
    packages=find_packages(),
    install_requires=['numpy', 'scipy', 'matplotlib'],
    python_requires='>=3.8',
)

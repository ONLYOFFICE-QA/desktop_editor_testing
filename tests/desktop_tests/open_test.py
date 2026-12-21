# -*- coding: utf-8 -*-
from os.path import isfile

from frameworks.host_control import HostInfo
from frameworks.test_exceptions import TestException, AppImageException, FlatPakException, SnapException
from rich import print
from ..tools import TestTools, TestData


class OpenTest:

    def __init__(self, test_data: TestData):
        self.data = test_data
        self.data.test_name = 'open_test'
        self.test_tools = TestTools(test_data=self.data)
        self.package_name = self.test_tools.desktop.package.name
        self.is_default_package = self.test_tools.desktop.data.is_default_package()

    def run(self):
        print(f"[green]|INFO| {self.package_name} package test running...")
        if self.data.install:
            self.update_desktop() if self.data.update_from else self.install_desktop()
        elif self.data.appimage_package:
            self._check_appimage_path()
        self.test_tools.check_installed() if self.is_default_package else None
        self.test_tools.check_correct_version()
        self.test_tools.desktop.set_license() if self.is_default_package else None
        self.test_tools.check_open_desktop(retries=self.data.open_retries)
        self.test_tools.check_open_files(self.data.path.good_files_dir)
        self.test_tools.write_results(f'Passed')
        self.test_tools.display.stop() if self.test_tools.virtual_display else None

    def install_desktop(self):
        if self.is_default_package:
            return self.test_tools.install_package(
                self.test_tools.desktop,
                custom_installer='rpm -Uvh' if HostInfo().name().lower() in ['opensuse'] else None
            )

        self._install_specific_linux_desktop()

    def _check_appimage_path(self):
        if not isfile(self.data.package_path or ''):
            self.test_tools.write_results('CANT_GET_PACKAGE')
            raise TestException(f"[red]|ERROR| AppImage file not found, --package-path: {self.data.package_path}")


    def _install_specific_linux_desktop(self):
        if self.test_tools.is_windows:
            raise TestException(f"Unable to install {self.package_name} package on windows")

        try:
            self.test_tools.desktop.package.install()
        except (SnapException, AppImageException, FlatPakException):
            self.test_tools.write_results(f"{self.package_name.upper()} INSTALL ERROR")

    def update_desktop(self):
        if not self.is_default_package:
            raise TestException(f"The {self.package_name} packege update is not supported")

        self.test_tools.install_package(
            self.test_tools.old_desktop,
            custom_installer='rpm -i' if HostInfo().name().lower() in ['opensuse'] else None
        )
        old_version = self.test_tools.old_desktop.get_version()
        if old_version != self.data.update_from:
            self.test_tools.write_results('NOT_INSTALLED')
            raise TestException(
                f"[red]|ERROR| Version {self.data.update_from} to update from is not installed. "
                f"Current version: {old_version}"
            )
        self.install_desktop()

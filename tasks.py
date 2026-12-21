# -*- coding: utf-8 -*-
from invoke import task
from tests import OpenTest, TestTools, TestData

PACKAGES = ('community', 'enterprise', 'snap', 'appimage', 'flatpak')


def _package_options(package: str, allowed: tuple = PACKAGES) -> dict:
    if package not in allowed:
        raise ValueError(f"Unknown package: {package}. Use one of: {', '.join(allowed)}")

    return dict(
        enterprise=package == 'enterprise',
        snap_package=package == 'snap',
        appimage_package=package == 'appimage',
        flatpak_package=package == 'flatpak'
    )


@task
def open_test(
        c,
        version: str = None,
        update_from: str = None,
        display: bool = False,
        config: str = None,
        telegram: bool = False,
        license: str = None,
        open_retries: int = 10,
        package: str = 'community',
        install: bool = False,
        package_path: str = None
):
    config = TestData(
        version=version,
        update_from=update_from,
        virtual_display=display,
        custom_config=config if config else None,
        telegram=telegram,
        license_file_path=license,
        open_retries=open_retries,
        install=install,
        package_path=package_path,
        **_package_options(package)
    )

    OpenTest(test_data=config).run()


@task
def install_desktop(
        c,
        version: str = None,
        config: str = None,
        license: str = None,
        debug: bool = False,
        package: str = 'community',
        install: bool = False
):
    tools = TestTools(
        TestData(
            version=version,
            virtual_display=False,
            custom_config=config if config else None,
            license_file_path=license,
            **_package_options(package, allowed=('community', 'enterprise'))
        )
    )

    tools.install_package(desktop=tools.desktop) if install else None
    tools.check_installed()
    tools.check_correct_version()
    tools.desktop.set_license()
    tools.desktop.open(debug_mode=debug)

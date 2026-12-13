# -*- coding: utf-8 -*-
from invoke import task
from tests import OpenTest, TestTools, TestData


@task
def open_test(
        c,
        version: str = None,
        update_from: str = None,
        display: bool = False,
        config: str = None,
        telegram: bool = False,
        license: str = None,
        snap: bool = False,
        appimage: bool = False,
        flatpak: bool = False,
        open_retries: int = 10,
        enterprise: bool = False
):
    config = TestData(
        version=version,
        update_from=update_from,
        virtual_display=display,
        custom_config=config if config else None,
        telegram=telegram,
        license_file_path=license,
        snap_package=snap,
        appimage_package=appimage,
        flatpak_package=flatpak,
        open_retries=open_retries,
        enterprise=enterprise
    )

    OpenTest(test_data=config).run()


@task
def install_desktop(
        c,
        version: str = None,
        config: str = None,
        license: str = None,
        debug: bool = False,
        enterprise: bool = False
):
    tools = TestTools(
        TestData(
            version=version,
            virtual_display=False,
            custom_config=config if config else None,
            license_file_path=license,
            enterprise=enterprise
        )
    )

    tools.install_package(desktop=tools.desktop)
    tools.check_installed()
    tools.check_correct_version()
    tools.desktop.set_license()
    tools.desktop.open(debug_mode=debug)

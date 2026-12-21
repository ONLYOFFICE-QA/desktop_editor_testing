# Desktop testing project

## Description

A project for testing ONLYOFFICE Desktop.

## Requirements

* Python 3.6 or newer

## Installing Python Libraries

* Create virtual environment

`python3 -m venv venv`

* activate virtual environment

`source ./venv/bin/activate`

* install requirements

`python3 install_requirements.py`

## Sending messages to Telegram

* To send test reports to Telegram,
you need to add two files to the `~/.telegram` directory:
  * `token` file containing the bot token
  * `chat` file with chat ID

## Getting Started

* activate virtual environment

`source ./venv/bin/activate`

### Command for starting desktop open test

`invoke open-test -v <version>`

#### Flags open-test command

`-v <version>` or `--version <version>` - specifies a testing version

`-d` or `--display` - to run tests in virtual display

`-c <path to custom config.json>` or `--config <path to custom config.json>` -
to specify a custom configuration file

`-t` or `--telegram` - to send the report to telegram

`-l` or `--license` - to specify the license file

`-p <package>` or `--package <package>` - the package to test: `community`
(default), `enterprise`, `snap`, `appimage` or `flatpak`. It replaces the
removed flags `--snap`, `--appimage`, `--flatpak` and `-e` / `--enterprise`.
`enterprise` is deb, rpm and exe only (no packages for Windows Vista/XP or
Ubuntu 14.04). A custom config from `-c` needs `package_enterprise` names and
`linux_enterprise_run_command` / `windows_enterprise_run_command`

`-i` or `--install` - to download and install the package before the test.
Without it nothing is downloaded or installed: the test checks the version
that is already installed

`-u <version>` or `--update-from <version>` - to test an update: the old
version is installed first, then the tested one. Needs `--install`;
`community` and `enterprise` only

`--package-path <path>` - the AppImage file that is already on the machine,
for `--package appimage` without `--install`. A missing file is reported as
`CANT_GET_PACKAGE`

#### Example open-test command

`invoke open-test -d -t -v 7.4.1.36 -c ./my_config.json` - open test of the
installed community package

`invoke open-test -d -i -p enterprise -v 10.0.5.56` - install the Enterprise
package and test it

`invoke open-test -d -p appimage --package-path ./x.AppImage -v 9.3.0.1` -
open test of an AppImage file

### Command for install desktop

`invoke install-desktop -v <version>`

#### Flags install-desktop command

`-v <version>` or `--version <version>` - specifies a testing version

`-c <path to custom config.json>` or `--config <path to custom config.json>` -
to specify a custom configuration file

`-l` or `--license` - to specify the license file

`-p <package>` or `--package <package>` - `community` (default) or
`enterprise`

`-i` or `--install` - to download and install the package. Without it the
command only checks the installed version, sets the license and opens the
editor

#### Example install-desktop command

`invoke install-desktop -i -v 7.4.1.36 -c ./my_config.json`

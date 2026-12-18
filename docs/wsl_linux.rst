.. _chapter-wsllinux:

==============
Running on WSL
==============

| Windows 10 または 11 を使っている場合は、 `Windows Subsystem for Linux (WSL) <https://en.wikipedia.org/wiki/Windows_Subsystem_for_Linux>`_ を利用して soshinki-firmware を実行することができます。
| You can run soshinki-firmware on Windows 10 or 11 by using `Windows Subsystem for Linux (WSL) <https://en.wikipedia.org/wiki/Windows_Subsystem_for_Linux>`_.

.. _section-wsllinux-installation:

Platform Dependencies
=====================

.. _section-wsllinux-platformdependencies:

* Ubuntu : Tested for ``24.04``. Please follow `Install Ubuntu on WSL2 - Ubuntu on WSL documentation <https://documentation.ubuntu.com/wsl/latest/howto/install-ubuntu-wsl2/>`_.

| 依存物のインストールには ``wsl`` を用います。
| Install the dependencies via ``wsl``.

| 管理者権限で PowerShell ターミナルを開いて、以下を実行します:
| Open PowerShell terminal as administrator and run:

.. code-block:: powershell

    # Ubuntu 24.04 on WSL
    > wsl --update
    > wsl --install Ubuntu-24.04

.. _section-wsllinux-dependencies:

Dependencies
============

| soshinki-firmware は Rust で記述されており、Rust コンパイラの **stable 版** ツールチェイン (バージョン 1.99.0 に固定) でビルドします。Rust ツールチェインは `mise <https://mise.jdx.dev/>`_ で管理します。
| soshinki-firmware is written in Rust and is built with the **stable** Rust toolchain (pinned to version 1.99.0). The Rust toolchain is managed by `mise <https://mise.jdx.dev/>`_.

Requirements for soshinki-firmware
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

* `Redis <https://github.com/redis/redis>`_ : Redis is the preferred, fastest, and most feature-rich cache, data structure server, and document and vector query engine.

Tools required
^^^^^^^^^^^^^^

* `mise <https://mise.jdx.dev/>`_ : mise is a polyglot tool version manager. It manages the Rust toolchain (stable 1.99.0) of this project.
* `GNU Make <https://www.gnu.org/software/make/>`_ : The build and run steps are defined in ``Makefile``.
* `GitHub CLI <https://cli.github.com/>`_ : ``gh`` is GitHub on the command line. It is used to authenticate to GitHub.
* `direnv <https://direnv.net/>`_ : direnv is an extension for your shell. It augments existing shells with a new feature that can load and unload environment variables depending on the current directory.
* `usbipd-win <https://github.com/dorssel/usbipd-win>`_ : Windows software for sharing locally connected USB devices to other machines, including Hyper-V guests and WSL 2.

.. _section-wsllinux-prerequisites:

Prerequisites
=============

Installing for Linux on WSL
^^^^^^^^^^^^^^^^^^^^^^^^^^^

Tested for **Windows 11 Pro 24H2** and **Ubuntu 24.04 on WSL2**.

| Ubuntu-24.04 ターミナルを開き、以下を実行します:
| Open Ubuntu-24.04 terminal and run:

| 依存物のインストールには ``apt`` を用います。
| Install the dependencies via ``apt``.

.. code-block:: bash

    $ sudo apt update -y
    $ sudo apt upgrade -y --no-install-recommends
    # basic dependencies
    $ sudo apt install -y build-essential make git curl usbutils

    # GitHub CLI
    $ sudo apt install -y gh
    $ gh --version

    # mise
    $ curl https://mise.run | sh
    $ printf '%s\n' 'eval "$(~/.local/bin/mise activate bash)"' | tee --append ~/.bashrc > /dev/null
    $ source ~/.bashrc
    $ mise --version

    # direnv
    $ sudo apt install -y direnv
    $ printf '%s\n' 'eval "$(direnv hook bash)"' | tee --append ~/.bashrc > /dev/null
    $ source ~/.bashrc

    # Redis (configured after getting the source)
    $ sudo apt install -y redis-server
    $ printf '%s\n' 'supervised systemd' | sudo tee --append /etc/redis/redis.conf > /dev/null

.. warning::

    | ``tee --append`` の ``--append`` を付け忘れないように注意してください。付け忘れると、変更対象ファイルの既存の内容が削除されてしまいます。
    | Be careful not to forget ``--append`` of ``tee --append``. If you do, the existing contents of the target files will be deleted.

| 管理者権限で PowerShell ターミナルを開いて、Windows 側に ``usbipd-win`` をインストールします。依存物のインストールには ``winget`` を用います。
| Open PowerShell terminal as administrator and install ``usbipd-win`` on Windows side. Install the tool via ``winget``.

.. code-block:: powershell

    # usbipd-win
    > winget install --interactive --exact dorssel.usbipd-win

.. _section-wsllinux-source:

Getting the source
==================

| Ubuntu-24.04 ターミナルを開いて、以下を実行します:
| Open Ubuntu-24.04 terminal and run:

.. code-block:: bash

    # authenticate to GitHub (only once)
    $ gh auth login
    $ gh auth setup-git
    $ gh auth status

    # get the soshinki-firmware source
    $ mkdir -p ~/lib
    $ cd ~/lib
    $ git clone https://github.com/questar-ac/soshinki-firmware.git
    $ cd soshinki-firmware

    # add the soshinki-firmware's specific configuration settings to redis.conf
    $ sudo tee --append /etc/redis/redis.conf < terminal_setup/.config/redis/soshinki_redis.conf > /dev/null
    $ sudo systemctl restart redis
    $ systemctl is-active redis
    active

    # set up the Rust toolchain (stable 1.99.0) by mise (only once)
    $ mise trust
    $ make setup
    ....    ....
    1.99.0-x86_64-unknown-linux-gnu (overridden by environment variable RUSTUP_TOOLCHAIN)

| ``make setup`` の最後に表示されるツールチェインが ``1.99.0-*`` であることを必ず確認してください。
| Make sure that the toolchain displayed at the end of ``make setup`` is ``1.99.0-*``.

.. _section-wsllinux-build:

Build Instructions
==================

| Ubuntu-24.04 ターミナルを開いて、以下を実行します:
| Open Ubuntu-24.04 terminal and run:

.. code-block:: bash

    $ cd ~/lib/soshinki-firmware
    # build soshinki-firmware (debug)
    $ make build
    # build soshinki-firmware (release)
    $ make release

| ``make`` のターゲットについては :ref:`Build Instructions <section-build>` を参照してください。
| For the ``make`` targets, see :ref:`Build Instructions <section-build>`.

.. _section-wsllinux-run:

Run Instructions
================

1. | 管理者権限で PowerShell ターミナルを開いて、計器が接続されている USB-シリアル・アダプタを WSL へアタッチします:
   | Open PowerShell terminal as administrator, and attach the USB-serial adapter connected to the measure to WSL:

.. code-block:: powershell

    # check if the USB-serial adapter is available on Windows side
    > usbipd list
    Connected:
    BUSID  VID:PID    DEVICE                                      STATE
    2-7    3554:fa09  USB Input Device                            Not shared
    2-10   8087:0033  Intel(R) Wireless Bluetooth(R)              Not shared
    4-2    0403:6001  USB Serial Converter                        Not shared

    # attach the USB-serial adapter to Ubuntu-24.04 on WSL
    # With "--busid <busid>", specify the ID for the USB-serial adapter connected to target measure-device
    > usbipd bind --busid 4-2
    > usbipd attach --wsl --busid 4-2

.. note::

    | ``usbipd bind`` は USB-シリアル・アダプタごとに一度だけ実行すれば済みます。``usbipd attach`` は Windows の再起動やアダプタの抜き差しのたびに必要です。
    | ``usbipd bind`` is needed only once for each USB-serial adapter. ``usbipd attach`` is needed every time Windows restarts or the adapter is reconnected.

2. | Ubuntu-24.04 ターミナルを開いて、以下を実行します:
   | Open Ubuntu-24.04 terminal and run:

.. code-block:: bash

    # check if the USB-serial adapter is accessible on Ubuntu-24.04 side
    $ lsusb
    Bus 001 Device 001: ID 1d6b:0002 Linux Foundation 2.0 root hub
    Bus 001 Device 002: ID 0403:6001 Future Technology Devices International, Ltd FT232 Serial (UART) IC
    Bus 002 Device 001: ID 1d6b:0003 Linux Foundation 3.0 root hub
    $ ls -l /dev/serial/by-id
    total 0
    lrwxrwxrwx 1 root root 13 Oct 12 03:55 usb-FTDI_USB_Serial_Converter_FTE3YEM3-if00-port0 -> ../../ttyUSB0
    # add your user-id to dialout group (only once; logout and login again after this)
    $ sudo usermod -a -G dialout $USER

    # move to the directory of soshinki-firmware source
    $ cd ~/lib/soshinki-firmware
    # place .env.debug and .envrc for Ubuntu
    $ make env-ubuntu
    # copy the root CA certificate for the MQTT broker (TLS) to the soshinki-firmware's specific place
    $ mkdir -p ~/.config/iot
    $ cp terminal_setup/.config/iot/ISRG_Root_X1.pem ~/.config/iot/

    # set the MQTT broker login (do not commit it)
    $ export IOT_MQTT_USERNAME='<mqtt_username>'
    $ export IOT_MQTT_PASSWORD='<mqtt_password>'

    # always allow direnv to load .envrc in the soshinki-firmware directory
    $ mkdir -p ~/.config/direnv
    $ printf '[whitelist]\nprefix = [ "%s" ]\n' "$PWD" | tee ~/.config/direnv/direnv.toml > /dev/null
    $ cd ..
    $ cd soshinki-firmware
    direnv: loading ~/lib/soshinki-firmware/.envrc
    direnv: export +SERIAL_PORT_NAMES +SERIAL_PORT_SPEEDS

    # run the soshinki-firmware program (debug)
    $ make run

| プログラムを停止するには :kbd:`Ctrl+C` を押します。起動引数や接続先の変更については :ref:`Run Instructions <section-run>` と :ref:`Configuration <chapter-configuration>` を参照してください。
| To stop the program, press :kbd:`Ctrl+C`. For changing the arguments or the connection destination, see :ref:`Run Instructions <section-run>` and :ref:`Configuration <chapter-configuration>`.

3. | プログラムの停止後 Ubuntu-24.04 側で USB-シリアル・アダプタをもう使わないなら、管理者権限で PowerShell ターミナルを開いて、以下を実行します:
   | If you do not use the USB-serial adapter anymore on Ubuntu-24.04 side after stopping the program, open PowerShell terminal as administrator and run:

.. code-block:: powershell

    # detach the USB-serial adapter from Ubuntu-24.04 on WSL
    > usbipd detach --busid 4-2
    > usbipd unbind --busid 4-2

.. note::

    | WSL2 をネットワーク ``mirrored`` モードで使っていて Ubuntu 側で UFW を有効にしている場合、``localhost`` への通信 (Redis やローカルの MQTT ブローカー) が ``loopback0`` インタフェースで破棄され、接続がタイムアウトするまで固まることがあります。その場合は ``loopback0`` 上の 127.0.0.1 宛て通信を UFW で許可してください。
    | If you use WSL2 in ``mirrored`` networking mode with UFW enabled on Ubuntu side, communication to ``localhost`` (Redis or a local MQTT broker) may be dropped on ``loopback0`` interface, and the connection hangs until it times out. In that case, allow the traffic to 127.0.0.1 on ``loopback0`` with UFW.

.. _subsection-wsllinux-build-vscode:

Build Instructions for using Visual Studio Code
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

1. | Windows 側で Visual Studio Code を開き、以下の操作を行います:
   | Open Visual Studio Code in Windows side and run:

- | 拡張機能 ``WSL`` をインストールします。
  | Install ``WSL`` extension.


.. image:: ./img/wsl_vscode_extensions_install_1.png
    :width: 800px
    :align: center


- | 拡張機能 ``rust-analyzer`` と ``CodeLLDB`` をインストールします。
  | Install ``rust-analyzer`` and ``CodeLLDB`` extensions.


.. image:: ./img/wsl_vscode_extensions_install_2.png
    :width: 800px
    :align: center


2. | Ubuntu-24.04 ターミナルを開いて、以下を実行します:
   | Open Ubuntu-24.04 terminal and run:

.. code-block:: bash

    # move to the directory of soshinki-firmware source
    $ cd ~/lib/soshinki-firmware
    # copy the root CA certificate for the MQTT broker (TLS) to the soshinki-firmware's specific place
    $ mkdir -p ~/.config/iot
    $ cp terminal_setup/.config/iot/ISRG_Root_X1.pem ~/.config/iot/

    # create an alias for Visual Studio Code in Windows side
    $ printf '%s\n' 'alias code='\''"/mnt/c/Program Files/Microsoft VS Code/bin/code"'\''' | tee --append ~/.bashrc > /dev/null
    $ source ~/.bashrc
    # open Visual Studio Code
    $ code .

3. | 開いた Visual Studio Code 内で以下の操作を行います:
   | In Visual Studio Code opened:

- | 拡張機能 ``rust-analyzer`` と ``CodeLLDB`` を Ubuntu 24.04 on WSL へインストールします。
  | Install ``rust-analyzer`` and ``CodeLLDB`` extensions in Ubuntu 24.04 on WSL.


.. image:: ./img/wsl_vscode_extensions_install_3.png
    :width: 800px
    :align: center


- | メニュー ``[ターミナル]`` > ``[ビルド タスクの実行...]`` を実行し、コマンドパレットに表示されたメニューから ``[rust: cargo build]`` を選択します。
  | Execute ``[Terminal]`` > ``[Run Build Task...]`` menu, then select ``[rust: cargo build]`` from the menus displayed in Command Palette.


.. image:: ./img/wsl_vscode_rust_build_menu.png
    :width: 800px
    :align: center

.. _subsection-wsllinux-run-vscode:

Run Instructions for using Visual Studio Code
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

1. | :ref:`Run Instructions <section-wsllinux-run>` の手順 1 と同様に、USB-シリアル・アダプタを WSL へアタッチします。
   | Attach the USB-serial adapter to WSL in the same way as step 1 of :ref:`Run Instructions <section-wsllinux-run>`.

2. | Ubuntu-24.04 ターミナルを開いて、以下を実行します:
   | Open Ubuntu-24.04 terminal and run:

.. code-block:: bash

    # check if the USB-serial adapter is accessible on Ubuntu-24.04 side
    $ ls /dev/ttyUSB*
    /dev/ttyUSB0

    # move to the directory of soshinki-firmware source
    $ cd ~/lib/soshinki-firmware
    # open Visual Studio Code
    $ code .

3. | 開いた Visual Studio Code 内で以下の操作を行います:
   | In Visual Studio Code opened:

- | 拡張機能 ``direnv`` をインストールします。
  | Install ``direnv`` extension.


.. image:: ./img/wsl_vscode_extensions_install_4.png
    :width: 800px
    :align: center


.. warning::

    | 同名の拡張機能が他にもあります。アイコンと作者が上のようになっている ``direnv`` を見つけてください。
    | There are other extensions with the same name. Please find the ``direnv`` with the above icon and author.

4. | Visual Studio Code 内で以下の操作を行います:
   | In Visual Studio Code:

.. raw:: html

    <style> .green {color:green} </style>

.. role:: green

- | ``[実行とデバッグ]`` パネルを開いて、 ``[実行とデバッグ]`` メニューから ``[Debug executable 'soshinki_fw' | Ubuntu]`` を選択します。
  | Open ``[Run and Debug]`` panel, and select ``[Debug executable 'soshinki_fw' | Ubuntu]`` from the ``[RUN AND DEBUG]`` menus.


.. image:: ./img/wsl_vscode_rundebug_menu_select.png
    :width: 800px
    :align: center


- | ``[実行とデバッグ]`` パネル内の [:green:`▷`] ボタンを押します (または、``[実行]`` > ``[デバッグの開始]`` メニューを実行します)。
  | Push [:green:`▷`] button in ``[Run and Debug]`` panel (or execute ``[Run]`` > ``[Start Debugging]`` menu).

- | 下のようなポップアップダイアログが表示されたら、 ``[Allow]`` ボタンを押してください。
  | Push ``[Allow]`` button if the pop-up dialog below is displayed.


.. image:: ./img/wsl_vscode_direnv_envrc_changed.png
    :width: 800px
    :align: center


- | プログラムがまだ実行状態でなければ、再度 [:green:`▷`] ボタンを押してください。
  | Push [:green:`▷`] button again, if the program is not yet running.

5. | プログラムの停止後、:ref:`Run Instructions <section-wsllinux-run>` の手順 3 と同様に、必要に応じて USB-シリアル・アダプタを WSL からデタッチします。
   | After stopping the program, detach the USB-serial adapter from WSL if needed, in the same way as step 3 of :ref:`Run Instructions <section-wsllinux-run>`.

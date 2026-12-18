.. _chapter-installation:

============
Installation
============

| 本章では、開発用 PC (Linux または macOS) 上で soshinki-firmware をビルド・実行する手順を説明します。ターゲット端末 Raspberry Pi への配置については :ref:`Deploying to Raspberry Pi <chapter-raspberrypi>` を参照してください。
| This chapter describes how to build and run soshinki-firmware on a development PC (Linux or macOS). For deployment to the target terminal Raspberry Pi, see :ref:`Deploying to Raspberry Pi <chapter-raspberrypi>`.

| USB-シリアル・アダプタの設定については :ref:`Setup USB-serial adapters <chapter-usbserial>` を参照してください。
| About setup of USB-serial adapters, see :ref:`Setup USB-serial adapters <chapter-usbserial>`.

| soshinki-firmware を Windows 上で実行したい場合は :ref:`Running on WSL <chapter-wsllinux>` を参照してください。
| If you want to run soshinki-firmware on Windows, see :ref:`Running on WSL <chapter-wsllinux>`.

.. _section-get-source:

Source code
===========

| ソースコードはこちらの `GitHub repository <https://github.com/questar-ac/soshinki-firmware>`_ で閲覧できます。
| The source code can be viewed from this `GitHub repository <https://github.com/questar-ac/soshinki-firmware>`_.

| これはプライベートリポジトリなので、あなた自身の GitHub アカウントと、コラボレータとしてのアクセス権限が必要です。また、GitHub CLI (``gh`` コマンド) を使って、あらかじめ GitHub への認証を済ませておく必要があります (手順は :ref:`Getting the source <section-getting-source>` を参照)。
| This is a private repository, so you need your own GitHub account with access permissions as a collaborator. You also need to authenticate to GitHub in advance by using GitHub CLI (``gh`` command) (see :ref:`Getting the source <section-getting-source>` for the steps).

| リポジトリのクローン:
| Cloning the repository:

.. code-block:: bash

    git clone https://github.com/questar-ac/soshinki-firmware.git

.. _section-dependencies:

Dependencies
============

| soshinki-firmware は Rust で記述されており、Rust コンパイラの **stable 版** ツールチェイン (バージョン 1.99.0 に固定) でビルドします。Rust ツールチェインは `mise <https://mise.jdx.dev/>`_ で管理します。
| soshinki-firmware is written in Rust and is built with the **stable** Rust toolchain (pinned to version 1.99.0). The Rust toolchain is managed by `mise <https://mise.jdx.dev/>`_.

Requirements for soshinki-firmware
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

* `Redis <https://github.com/redis/redis>`_ : Redis is the preferred, fastest, and most feature-rich cache, data structure server, and document and vector query engine.

  | soshinki-firmware は、計測データの一時保存先として端末上の Redis を使用します。
  | soshinki-firmware uses Redis on the terminal as a temporary store of measurement data.

Tools required
^^^^^^^^^^^^^^

* `mise <https://mise.jdx.dev/>`_ : mise is a polyglot tool version manager. It manages the Rust toolchain (stable 1.99.0) of this project.
* `GNU Make <https://www.gnu.org/software/make/>`_ : The build and run steps are defined in ``Makefile``.
* `GitHub CLI <https://cli.github.com/>`_ : ``gh`` is GitHub on the command line. It is used to authenticate to GitHub.
* `direnv <https://direnv.net/>`_ : direnv is an extension for your shell. It augments existing shells with a new feature that can load and unload environment variables depending on the current directory.

.. _section-prerequisites:

Prerequisites
=============

.. _section-prerequisites-linux:

Installing for Linux
^^^^^^^^^^^^^^^^^^^^

Tested for **Ubuntu 24.04**.

| 依存物のインストールには ``apt`` を用います。
| Install the dependencies via ``apt``.

.. code-block:: bash

    $ sudo apt update -y
    $ sudo apt upgrade -y --no-install-recommends
    # basic dependencies
    $ sudo apt install -y build-essential make git curl

    # disable brltty.service (it grabs USB-serial adapters)
    $ sudo systemctl mask brltty-udev.service
    $ sudo systemctl stop brltty-udev.service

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

.. note::

    | GitHub CLI の最新版を使いたい場合は、`公式のインストール手順 <https://github.com/cli/cli/blob/trunk/docs/install_linux.md>`_ に従って GitHub の apt リポジトリから導入してください。
    | If you want the latest GitHub CLI, install it from the GitHub apt repository by following the `official installation instructions <https://github.com/cli/cli/blob/trunk/docs/install_linux.md>`_.

.. warning::

    | ``tee --append`` の ``--append`` を付け忘れないように注意してください。付け忘れると、変更対象ファイルの既存の内容が削除されてしまいます。
    | Be careful not to forget ``--append`` of ``tee --append``. If you do, the existing contents of the target files will be deleted.

Jump to :ref:`Getting the source <section-getting-source>` for the next step.

.. _section-prerequisites-macos:

Installing for macOS
^^^^^^^^^^^^^^^^^^^^

For **macOS Sequoia** (Apple silicon).

| 依存物のインストールには ``brew`` を用います。
| Install the dependencies via ``brew``.

.. code-block:: bash

    % brew update
    # basic dependencies (make is provided by Xcode Command Line Tools)
    % xcode-select --install
    % brew install git

    # GitHub CLI
    % brew install gh

    # mise
    % brew install mise
    % printf '%s\n' 'eval "$(mise activate zsh)"' | tee --append ~/.zshrc > /dev/null
    % source ~/.zshrc

    # direnv
    % brew install direnv
    % printf '%s\n' 'eval "$(direnv hook zsh)"' | tee --append ~/.zshrc > /dev/null
    % source ~/.zshrc

    # Redis (configured after getting the source)
    % brew install redis

Jump to :ref:`Getting the source <section-getting-source>` for the next step.

.. _section-getting-source:

Getting the source
==================

| ``gh`` コマンドで GitHub へ認証し、``git`` コマンドがその認証情報を使うように設定してから、ソースコードをクローンします。
| Authenticate to GitHub with ``gh`` command, set up ``git`` command to use the credentials, and then clone the source code.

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

.. _section-setup-redis:

Configuring Redis
=================

| soshinki-firmware 固有の Redis 設定 (ユーザーとパスワード) を Redis の設定ファイルに追加します。
| Add the soshinki-firmware specific Redis settings (users and passwords) to the Redis configuration file.

Linux
^^^^^

.. code-block:: bash

    $ cd ~/lib/soshinki-firmware
    # add the soshinki-firmware's specific configuration settings to redis.conf
    $ sudo tee --append /etc/redis/redis.conf < terminal_setup/.config/redis/soshinki_redis.conf > /dev/null
    $ sudo systemctl restart redis
    $ systemctl is-active redis
    active

macOS
^^^^^

.. code-block:: bash

    % cd ~/lib/soshinki-firmware
    # add the soshinki-firmware's specific configuration settings to redis.conf
    % tee --append "$(brew --prefix)"/etc/redis.conf < scripts/macos/redis/soshinki_redis.conf > /dev/null
    % brew services restart redis

.. _section-setup-toolchain:

Setting up the Rust toolchain
=============================

| mise を使って、プロジェクトの Rust ツールチェイン (stable 版 1.99.0) を導入します。この操作は初回に一度だけ行います。
| Install the Rust toolchain (stable 1.99.0) of the project by using mise. You need to do this only once.

.. code-block:: bash

    $ cd ~/lib/soshinki-firmware
    $ mise trust
    $ make setup
    mise install
    ....    ....
    mise exec -- rustup show active-toolchain
    1.99.0-x86_64-unknown-linux-gnu (overridden by environment variable RUSTUP_TOOLCHAIN)

| ``make setup`` の最後に表示されるツールチェインが ``1.99.0-*`` であることを必ず確認してください。soshinki-firmware は nightly 版でしか提供されない機能を使用しないため、stable 版でコンパイルできます。
| Make sure that the toolchain displayed at the end of ``make setup`` is ``1.99.0-*``. soshinki-firmware does not use any nightly-only features, so it compiles with the stable toolchain.

| プロジェクト直下の ``mise.toml`` と ``rust-toolchain.toml`` によって、このディレクトリ内では stable 版 1.99.0 が自動的に使われます。
| By ``mise.toml`` and ``rust-toolchain.toml`` at the top of the project, the stable toolchain 1.99.0 is used automatically in this directory.

.. code-block:: toml

    # mise.toml
    [settings]
    idiomatic_version_file_enable_tools = ["rust"]

    # rust-toolchain.toml
    [toolchain]
    channel = "1.99.0"

.. _section-build:

Build Instructions
==================

.. _section-build-unix:

Building for Linux or macOS
^^^^^^^^^^^^^^^^^^^^^^^^^^^

| ビルドは ``make`` コマンドで行います。``make`` (または ``make help``) で利用できるターゲットの一覧が表示されます。
| Build with ``make`` command. ``make`` (or ``make help``) displays the list of available targets.

.. code-block:: bash

    $ cd ~/lib/soshinki-firmware
    # list the make targets
    $ make help
    # build soshinki-firmware (debug)
    $ make build
    # build soshinki-firmware (release)
    $ make release

.. list-table::
    :header-rows: 1
    :widths: 1, 3

    * - Target
      - Description
    * - ``make check``
      - コンパイルチェック (debug) / Compile check (debug)
    * - ``make build``
      - debug ビルド / Debug build
    * - ``make release``
      - release ビルド / Release build
    * - ``make test``
      - テストを実行する / Run the tests
    * - ``make clippy``
      - clippy で静的解析する / Lint with clippy
    * - ``make fmt``
      - rustfmt で整形する / Format with rustfmt
    * - ``make clean``
      - ビルド成果物を削除する / Remove the build artifacts

| ``make`` は内部で ``mise exec -- cargo ...`` を実行します。ビルド成果物は ``target/debug/soshinki_fw`` (release 版は ``target/release/soshinki_fw``) に生成されます。
| ``make`` runs ``mise exec -- cargo ...`` internally. The executable is built at ``target/debug/soshinki_fw`` (``target/release/soshinki_fw`` for release).

.. note::

    | 実行ファイル名は、Rust パッケージ名を引き継いで ``soshinki_fw`` のままです。
    | The executable name remains ``soshinki_fw``, inherited from the Rust package name.

.. _section-run:

Run Instructions
================

| 実行前に以下のものが必要です。
| The following are required before running.

- | Redis が稼働していること (:ref:`Configuring Redis <section-setup-redis>`)
  | Redis is running (:ref:`Configuring Redis <section-setup-redis>`)
- | 計器が USB-シリアル・アダプタ経由で接続されていること (:ref:`Setup USB-serial adapters <chapter-usbserial>`)
  | Measures are connected via USB-serial adapters (:ref:`Setup USB-serial adapters <chapter-usbserial>`)
- | 環境変数定義ファイル ``.env.debug`` (release 版は ``.env.release``) と、MQTT ブローカーへの接続情報 (:ref:`Configuration <chapter-configuration>`)
  | The environment file ``.env.debug`` (``.env.release`` for release) and the connection settings for the MQTT broker (:ref:`Configuration <chapter-configuration>`)

.. _section-run-unix:

Running for Linux
^^^^^^^^^^^^^^^^^

.. code-block:: bash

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

    # check if the USB-serial adapter is available on the system
    $ lsusb
    Bus 001 Device 001: ID 1d6b:0002 Linux Foundation 2.0 root hub
    Bus 001 Device 002: ID 0403:6001 Future Technology Devices International, Ltd FT232 Serial (UART) IC
    Bus 002 Device 001: ID 1d6b:0003 Linux Foundation 3.0 root hub
    $ ls -l /dev/ttyUSB*
    crw-rw---- 1 root dialout 188, 0 Jun 20 09:03 /dev/ttyUSB0
    # add your user-id to dialout group
    $ sudo usermod -a -G dialout $USER

    # Logout here

    # Login again

    # always allow direnv to load .envrc in the soshinki-firmware directory
    $ cd ~/lib/soshinki-firmware
    $ mkdir -p ~/.config/direnv
    $ printf '[whitelist]\nprefix = [ "%s" ]\n' "$PWD" | tee ~/.config/direnv/direnv.toml > /dev/null
    $ cd ..
    $ cd soshinki-firmware
    direnv: loading ~/lib/soshinki-firmware/.envrc
    direnv: export +SERIAL_PORT_NAMES +SERIAL_PORT_SPEEDS

    # run the soshinki-firmware program (debug)
    $ make run

| プログラムを停止するには :kbd:`Ctrl+C` を押します。
| To stop the program, press :kbd:`Ctrl+C`.

| シリアルポートは、``.envrc`` (direnv) の ``SERIAL_PORT_NAMES`` / ``SERIAL_PORT_SPEEDS`` / ``SERIAL_MEASURE_FLAGS`` で指定します。``ARGS`` 変数で起動引数として指定することもできます (:ref:`Command-line arguments <section-configuration-args>` を参照)。
| The serial ports are given by ``SERIAL_PORT_NAMES`` / ``SERIAL_PORT_SPEEDS`` / ``SERIAL_MEASURE_FLAGS`` in ``.envrc`` (direnv). You can also give them as command-line arguments with ``ARGS`` variable (see :ref:`Command-line arguments <section-configuration-args>`).

.. code-block:: bash

    # noise meter (19200bps) on /dev/ttyUSB0, vibration meter (19200bps) on /dev/ttyUSB1,
    # weather station (9600bps, flag w1) on /dev/ttyUSB2
    $ make run ARGS="/dev/ttyUSB0 /dev/ttyUSB1 /dev/ttyUSB2 19200 19200 9600 - - w1"

    # release build
    $ make run-release

    # log level (default: debug)
    $ make run RUST_LOG=info

| ローカルで稼働している soshinki-backend の MQTT ブローカー (平文 TCP) へ接続して実行するには ``make run-backend`` を使います。
| To run with the MQTT broker of soshinki-backend running locally (plain TCP), use ``make run-backend``.

.. code-block:: bash

    $ make run-backend MQTT_HOST=localhost MQTT_PORT=1883

.. _section-run-macos:

Running for macOS
^^^^^^^^^^^^^^^^^

.. code-block:: bash

    # move to the directory of soshinki-firmware source
    % cd ~/lib/soshinki-firmware
    # place .env.debug and .envrc for macOS
    % make env-macos
    # copy the root CA certificate for the MQTT broker (TLS) to the soshinki-firmware's specific place
    % mkdir -p ~/.config/iot
    % cp terminal_setup/.config/iot/ISRG_Root_X1.pem ~/.config/iot/

    # set the MQTT broker login (do not commit it)
    % export IOT_MQTT_USERNAME='<mqtt_username>'
    % export IOT_MQTT_PASSWORD='<mqtt_password>'

    # check if the USB-serial adapter is available on the system
    % ls /dev/tty.*
    /dev/tty.usbserial-FTE3YEM3

    # always allow direnv to load .envrc in the soshinki-firmware directory
    % mkdir -p ~/.config/direnv
    % printf '[whitelist]\nprefix = [ "%s" ]\n' "$PWD" | tee ~/.config/direnv/direnv.toml > /dev/null
    % cd ..
    % cd soshinki-firmware
    direnv: loading ~/lib/soshinki-firmware/.envrc
    direnv: export +SERIAL_PORT_NAMES +SERIAL_PORT_SPEEDS

    # run the soshinki-firmware program (debug)
    % make run

.. note::

    | ``.envrc`` の ``SERIAL_PORT_NAMES`` は、``ls /dev/tty.*`` で確認したデバイスファイル名に合わせて変更してください。
    | Change ``SERIAL_PORT_NAMES`` in ``.envrc`` to the device file name you checked with ``ls /dev/tty.*``.

.. _subsection-build-unix-vscode:

Build Instructions for using Visual Studio Code
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

| Visual Studio Code を使ってビルド・デバッグ実行することもできます。以下の手順の前に、:ref:`Setting up the Rust toolchain <section-setup-toolchain>` までを済ませておいてください。
| You can also build and debug with Visual Studio Code. Before the steps below, complete the steps up to :ref:`Setting up the Rust toolchain <section-setup-toolchain>`.

Building for using Visual Studio Code
-------------------------------------

1. | ターミナルを開いて、以下を実行します:
   | Open Terminal and run:

.. code-block:: bash

    # move to the directory of soshinki-firmware source
    $ cd ~/lib/soshinki-firmware

    # copy the root CA certificate for the MQTT broker (TLS) to the soshinki-firmware's specific place
    $ mkdir -p ~/.config/iot
    $ cp terminal_setup/.config/iot/ISRG_Root_X1.pem ~/.config/iot/

    # open Visual Studio Code
    $ code .

2. | Visual Studio Code 内で以下の操作を行います:
   | In Visual Studio Code:

- | 拡張機能 ``rust-analyzer`` と ``CodeLLDB`` をインストールします。
  | Install ``rust-analyzer`` and ``CodeLLDB`` extensions.


.. image:: ./img/ubuntu_vscode_extensions_install_1.png
    :width: 800px
    :align: center


-  | メニュー ``[ターミナル]`` > ``[ビルド タスクの実行...]`` を実行し、コマンドパレットに表示されたメニューから ``[rust: cargo build]`` を選択します。
   | Execute ``[Terminal]`` > ``[Run Build Task...]`` menu, then select ``[rust: cargo build]`` from the menus displayed in Command Palette.


.. image:: ./img/ubuntu_vscode_rust_build_menu.png
    :width: 800px
    :align: center

.. _subsection-run-unix-vscode:

Run Instructions for using Visual Studio Code
---------------------------------------------

1. | ターミナルを開いて、以下を実行します:
   | Open Terminal and run:

.. code-block:: bash

    # move to the directory of soshinki-firmware source
    $ cd ~/lib/soshinki-firmware

    # open Visual Studio Code
    $ code .

2. | 開いた Visual Studio Code 内で以下の操作を行います:
   | In Visual Studio Code opened:

- | 拡張機能 ``direnv`` をインストールします。
  | Install ``direnv`` extension.


.. image:: ./img/ubuntu_vscode_extensions_install_2.png
    :width: 800px
    :align: center

.. warning::

    | 同名の拡張機能が他にもあります。アイコンと作者が上のようになっている ``direnv`` を見つけてください。
    | There are other extensions with the same name. Please find the ``direnv`` with the above icon and author.

3. | Visual Studio Code 内で以下の操作を行います:
   | In Visual Studio Code:

.. raw:: html

    <style> .green {color:green} </style>

.. role:: green

- | ``[実行とデバッグ]`` パネルを開いて、 ``[実行とデバッグ]`` メニューから ``[Debug executable 'soshinki_fw' | Ubuntu]`` を選択します。
  | Open ``[Run and Debug]`` panel, and select ``[Debug executable 'soshinki_fw' | Ubuntu]`` from the ``[RUN AND DEBUG]`` menus.


.. image:: ./img/ubuntu_vscode_rundebug_menu_select.png
    :width: 800px
    :align: center


.. note::

    | macOS 上で Visual Studio Code を使っている場合は、 ``[実行とデバッグ]`` メニューから ``[Debug executable 'soshinki_fw' | macOS]`` を選択してください。
    | Please select ``[Debug executable 'soshinki_fw' | macOS]`` from the ``[RUN AND DEBUG]`` menus if you are using Visual Studio Code on macOS.

.. note::

    | これらのデバッグ構成は、起動前に ``make env-ubuntu`` (macOS では ``make env-macos``) と同じ処理を行い、``.env.debug`` と ``.envrc`` を配置します。
    | These debug configurations do the same as ``make env-ubuntu`` (``make env-macos`` on macOS) before launching, and place ``.env.debug`` and ``.envrc``.


- | ``[実行とデバッグ]`` パネル内の [:green:`▷`] ボタンを押します (または、``[実行]`` > ``[デバッグの開始]`` メニューを実行します)。
  | Push [:green:`▷`] button in ``[Run and Debug]`` panel (or execute ``[Run]`` > ``[Start Debugging]`` menu).

- | 下のようなポップアップダイアログが表示されたら、 ``[Allow]`` ボタンを押してください。
  | Push ``[Allow]`` button if the pop-up dialog below is displayed.


.. image:: ./img/ubuntu_vscode_direnv_envrc_changed.png
    :width: 800px
    :align: center


- | プログラムがまだ実行状態でなければ、再度 [:green:`▷`] ボタンを押してください。
  | Push [:green:`▷`] button again, if the program is not yet running.

.. _chapter-raspberrypi:

=========================
Deploying to Raspberry Pi
=========================

| ターゲット端末 Raspberry Pi 向けの実行ファイルは、開発用 PC (Linux / WSL) 上でクロスビルドします。ターゲット端末のハードウェアと OS については :ref:`Target Platforms <chapter-platforms>` を参照してください。
| The executable for the target terminal Raspberry Pi is cross-built on a development PC (Linux / WSL). For the hardware and OS of the target terminal, see :ref:`Target Platforms <chapter-platforms>`.

.. _section-raspberrypi-crossbuild:

Cross-building
==============

| クロスビルドには `cargo-zigbuild <https://github.com/rust-cross/cargo-zigbuild>`_ を使い、`Zig <https://ziglang.org/>`_ をクロスリンカとして使用します (``sudo`` は不要です)。初回のみ ``make setup-cross`` でクロスビルド環境を導入します。Rust ツールチェインのバージョンを変更したとき (例: nightly 版から stable 版 1.99.0 への移行) も、クロスビルド用ターゲットはツールチェインごとに必要なため、``make setup-cross`` を再度実行してください。
| Cross-building uses `cargo-zigbuild <https://github.com/rust-cross/cargo-zigbuild>`_ with `Zig <https://ziglang.org/>`_ as the cross linker (no ``sudo`` is needed). Install the cross-build environment with ``make setup-cross`` only the first time. Run ``make setup-cross`` again when the Rust toolchain version changes (e.g. the move from nightly to stable 1.99.0), because the cross-build targets are installed per toolchain.

.. code-block:: bash

    $ cd ~/lib/soshinki-firmware
    # install rustup targets, cargo-zigbuild and zig (only once)
    $ make setup-cross

    # ARMv7 (32-bit) release build
    $ make build-arm-release
    # => target/armv7-unknown-linux-gnueabihf/release/soshinki_fw

.. list-table::
    :header-rows: 1
    :widths: 1, 3

    * - Target
      - Description
    * - ``make build-arm``
      - ARMv7 (32-bit) debug build
    * - ``make build-arm-release``
      - ARMv7 (32-bit) release build
    * - ``make build-arm64``
      - ARM64 debug build
    * - ``make build-arm64-release``
      - ARM64 release build

| 生成される実行ファイルは glibc 2.31 (Debian bullseye) 以降で動作します。
| The built executable runs on glibc 2.31 (Debian bullseye) or later.

.. _section-raspberrypi-deploy:

Deploying to a running terminal
===============================

| SSH で接続できる稼働中の端末へは、以下のコマンドでビルド・配置・起動を一度に行えます。
| For a running terminal reachable over SSH, the following commands build, deploy and start the program at once.

.. code-block:: bash

    # release build: deploy and start it as a systemd service
    $ make deploy-raspi-release RASPI_HOST=<host_name>

    # debug build: deploy and start it under gdbserver for remote debugging
    $ make deploy-raspi-debug RASPI_HOST=<host_name>

| ``make deploy-raspi-release`` は、``.env/.env.release.raspi`` を ``.env.release`` として配置し、実行ファイル・設定ファイル (Redis、systemd、ルート CA 証明書) を端末へ転送して、systemd ユーザーサービス ``soshinki-fw.service`` として起動します。
| ``make deploy-raspi-release`` places ``.env/.env.release.raspi`` as ``.env.release``, transfers the executable and the configuration files (Redis, systemd and the root CA certificate) to the terminal, and starts the program as the systemd user service ``soshinki-fw.service``.

.. warning::

    | MQTT のユーザー名・パスワード (``IOT_MQTT_USERNAME`` / ``IOT_MQTT_PASSWORD``) は端末上の ``~/.env.release`` で設定し、リポジトリにはコミットしないでください。
    | Set the MQTT user name and password (``IOT_MQTT_USERNAME`` / ``IOT_MQTT_PASSWORD``) in ``~/.env.release`` on the terminal, and do not commit them to the repository.

.. _section-raspberrypi-image:

Creating a boot image
=====================

| 新しい端末用の Raspberry Pi OS 起動イメージは ``scripts/image-gen/image-gen.sh`` で作成します。イメージには soshinki-firmware の実行ファイル、Redis、設定ファイル一式が組み込まれます。
| A Raspberry Pi OS boot image for a new terminal is created with ``scripts/image-gen/image-gen.sh``. The image includes the soshinki-firmware executable, Redis and all the configuration files.

.. code-block:: bash

    $ cd ~/lib/soshinki-firmware
    $ make build-arm-release
    $ cd scripts/image-gen
    $ sudo ./image-gen.sh [-c EXTRA_CONFIG] [DEVICE_ID]

- | ``DEVICE_ID`` には小文字のデバイス ID を指定します (省略時 ``ska00010``)。デバイス ID の規則は :ref:`Device ID <section-configuration-deviceid>` を参照してください。
  | Give the device ID in lowercase as ``DEVICE_ID`` (default ``ska00010``). For the rules of device IDs, see :ref:`Device ID <section-configuration-deviceid>`.
- | ``DEVICE_ID`` から、ホスト名 (``<DEVICE_ID>-soshinki``) と ``APP_DEVICE_ID`` (大文字) が導かれ、``APP_DEVICE_ID`` は端末の ``~/.env.release`` に書き込まれます。``IOT_CLIENT_ID`` は ``{device_id}-soshinki`` のままで、ファームウェアが起動時に ``APP_DEVICE_ID`` から展開します。
  | The host name (``<DEVICE_ID>-soshinki``) and ``APP_DEVICE_ID`` (uppercase) are derived from ``DEVICE_ID``, and ``APP_DEVICE_ID`` is written to ``~/.env.release`` on the terminal. ``IOT_CLIENT_ID`` stays ``{device_id}-soshinki`` and the firmware expands it from ``APP_DEVICE_ID`` at startup.
- | MQTT ブローカーの認証情報は、リポジトリ外の認証情報ファイル (``scripts/cloud-backend/fetch-credentials.sh`` で作成) から読み込まれ、イメージ内の ``~/.env.release`` に書き込まれます。
  | The MQTT broker credentials are read from a credentials file outside the repository (created by ``scripts/cloud-backend/fetch-credentials.sh``) and written to ``~/.env.release`` in the image.

.. note::

    | 作成した起動イメージでは ``soshinki-fw.service`` は有効化されていません。端末のネットワーク初期設定を済ませた後に、手動で起動してください。
    | ``soshinki-fw.service`` is not enabled in the created boot image. Start it manually after the initial network settings of the terminal.

.. _section-raspberrypi-service:

Running as a service
====================

| 端末上では、soshinki-firmware は systemd ユーザーサービス ``soshinki-fw.service`` として稼働します。異常終了した場合は自動的に再起動されます。
| On the terminal, soshinki-firmware runs as the systemd user service ``soshinki-fw.service``. It is restarted automatically if it terminates abnormally.

.. code-block:: ini

    # ~/.config/systemd/user/soshinki-fw.service
    [Unit]
    Description=Firmware for Soshinki terminal

    [Service]
    WorkingDirectory=/home/soshinki
    ExecStart=/home/soshinki/bin/soshinki_fw
    Restart=always
    Environment=ENV_FILE=/home/soshinki/.env.release

    [Install]
    WantedBy=default.target

.. code-block:: bash

    # enable and start the service (logged in as the "soshinki" user)
    $ cd ~/.config/systemd/user
    $ ./start_soshinki-fw.service.sh

    # check the status and the logs
    $ systemctl --user status soshinki-fw.service
    $ journalctl --user -u soshinki-fw.service -f

    # stop the service
    $ systemctl --user stop soshinki-fw.service

| 端末上の主なファイルの配置は以下のとおりです。
| The main files on the terminal are placed as follows.

.. list-table::
    :header-rows: 1
    :widths: 2, 3

    * - Path
      - Description
    * - ``/home/soshinki/bin/soshinki_fw``
      - | 実行ファイル
        | Executable
    * - ``/home/soshinki/.env.release``
      - | 環境変数定義ファイル (:ref:`Configuration <chapter-configuration>`)
        | Environment file (:ref:`Configuration <chapter-configuration>`)
    * - ``/home/soshinki/.config/iot/ISRG_Root_X1.pem``
      - | MQTT ブローカー (TLS) 用ルート CA 証明書
        | Root CA certificate for the MQTT broker (TLS)
    * - ``/home/soshinki/.config/redis/``
      - | Redis の設定ファイルと導入スクリプト
        | Redis configuration file and setup script
    * - ``/home/soshinki/.config/systemd/user/``
      - | systemd サービスユニットファイルと起動スクリプト
        | systemd service unit file and start script

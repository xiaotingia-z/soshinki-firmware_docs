.. _chapter-configuration:

=============
Configuration
=============

| soshinki-firmware の動作は、環境変数定義ファイル (dotenv 形式)、環境変数、起動引数で設定します。
| The behavior of soshinki-firmware is configured by an environment file (dotenv format), environment variables and command-line arguments.

.. _section-configuration-envfile:

Environment file
================

| soshinki-firmware は、起動時に環境変数 ``ENV_FILE`` で指定されたファイルを読み込みます。``ENV_FILE`` が未設定の場合は、プログラムを起動したディレクトリの以下のファイルを読み込みます。
| At startup, soshinki-firmware reads the file given by the environment variable ``ENV_FILE``. If ``ENV_FILE`` is not set, it reads the following file in the directory where the program was started.

.. list-table::
    :header-rows: 1
    :widths: 1, 2

    * - Build
      - Environment file
    * - debug
      - ``.env.debug``
    * - release
      - ``.env.release``

| すでに設定されている環境変数は、ファイル内の定義で上書きされません。このため、ファイルを編集せずに、環境変数で一時的に設定を変更できます (例: ``IOT_MQTT_PASSWORD`` をファイルに書かずに渡す)。
| Environment variables that are already set are not overwritten by the definitions in the file. So you can change settings temporarily with environment variables without editing the file (e.g. pass ``IOT_MQTT_PASSWORD`` without writing it in the file).

| プラットホーム別の環境変数定義ファイルの雛形は、リポジトリの ``.env/`` に格納されています。``make env-*`` で所定の場所に配置します。
| Templates of the environment files for each platform are stored in ``.env/`` of the repository. ``make env-*`` places them.

.. list-table::
    :header-rows: 1
    :widths: 1, 2

    * - Command
      - Description
    * - ``make env-ubuntu``
      - ``.env/.env.debug`` → ``.env.debug``, ``.env/.envrc.ubuntu`` → ``.envrc``
    * - ``make env-macos``
      - ``.env/.env.debug`` → ``.env.debug``, ``.env/.envrc.macos`` → ``.envrc``
    * - ``make env-raspi-debug``
      - ``.env/.env.debug.raspi`` → ``.env.debug``
    * - ``make env-raspi-release``
      - ``.env/.env.release.raspi`` → ``.env.release``

| 環境変数定義ファイルの例 (``.env/.env.release.raspi``):
| Example of an environment file (``.env/.env.release.raspi``):

.. code-block:: bash

    APP_VERSION=0.5.0
    APP_DEVICE_ID="SKZ00010"

    SERIAL_PORT_NAMES="/dev/ttyAMA2,/dev/ttyAMA3,/dev/ttyUSB0"
    SERIAL_PORT_SPEEDS=19200,19200,9600
    SERIAL_MEASURE_FLAGS=",,w1"

    DATA_NOISE_VERSION="20261028"
    DATA_VIBRATION_VERSION="20261028"
    DATA_WEATHER_VERSION="20261028"

    DB_PORT=6379
    DB_PASSWORD="<redis_password>"

    IOT_CLIENT_ID="{device_id}-soshinki"
    IOT_ENDPOINT_URI="questar-net.dev"
    IOT_ENDPOINT_PORT=8883
    IOT_CA_PATH="/home/soshinki/.config/iot/ISRG_Root_X1.pem"
    IOT_CLIENT_CERT_PATH=
    IOT_CLIENT_KEY_PATH=
    # Broker login for soshinki-backend (8883). Set on the device; do not commit the password.
    #IOT_MQTT_USERNAME=
    #IOT_MQTT_PASSWORD=
    IOT_SUBSCRIBE_TOPIC="questar/soshinki/{device_id}/commands/request/json"
    IOT_PUBLISH_TOPICS1="questar/soshinki/noise/data_measure"
    IOT_PUBLISH_TOPICS2="questar/soshinki/vibration/data_measure"
    IOT_PUBLISH_TOPICS3="questar/soshinki/weather/data_measure"

.. _section-configuration-envvars:

Environment variables
=====================

Application
^^^^^^^^^^^

.. list-table::
    :header-rows: 1
    :widths: 1, 3

    * - Name
      - Description
    * - ``APP_VERSION``
      - | 本プログラムのバージョン。
        | Version of this program.
    * - ``APP_DEVICE_ID``
      - | 本プログラムが稼働する端末の固有デバイス ID (必須)。英数字以外の文字を除去し、英字を小文字にした値が MQTT メッセージの ``device_id`` およびトピックの ``{device_id}`` に使われます (例: ``SKZ-00010`` → ``skz00010``)。変換後の値が空の場合は起動エラーになります。
        | Unique device ID of the terminal on which this program runs (required). The value with non-alphanumeric characters removed and letters lowercased is used as ``device_id`` of MQTT messages and ``{device_id}`` of topics (e.g. ``SKZ-00010`` → ``skz00010``). If the converted value is empty, the program fails to start.

Serial ports
^^^^^^^^^^^^

| シリアルポートの設定は、:ref:`起動引数 <section-configuration-args>` が与えられた場合はそちらが優先されます。
| If :ref:`command-line arguments <section-configuration-args>` are given, they take precedence over these serial port settings.

.. list-table::
    :header-rows: 1
    :widths: 1, 3

    * - Name
      - Description
    * - ``SERIAL_PORT_NAMES``
      - | 計器が接続されているシリアルポートのデバイスファイルのカンマ区切りリスト (1〜3 個)。
        | Comma-separated list (1 to 3 items) of the device files of the serial ports that the measures are connected to.
    * - ``SERIAL_PORT_SPEEDS``
      - | 各シリアルポートのボーレートのカンマ区切りリスト。``SERIAL_PORT_NAMES`` より項目が少ない場合は、最後の値で補完されます。
        | Comma-separated list of the baud rates of the serial ports. If it has fewer items than ``SERIAL_PORT_NAMES``, it is filled with the last value.
    * - ``SERIAL_MEASURE_FLAGS``
      - | 各シリアルポートの :ref:`計器フラグ <section-measuresetup-detection>` のカンマ区切りリスト。空の項目は自動判別を意味します。定義されている値は ``w1`` (misol Weather Station WH24C) のみです。
        | Comma-separated list of the :ref:`measure flags <section-measuresetup-detection>` of the serial ports. An empty item means automatic detection. The only defined value is ``w1`` (misol Weather Station WH24C).

| 開発用 PC では、これらの変数は通常 direnv により ``.envrc`` から設定されます。
| On a development PC, these variables are usually set from ``.envrc`` by direnv.

.. code-block:: bash

    # .envrc
    export SERIAL_PORT_NAMES="/dev/ttyUSB0,/dev/ttyUSB1,/dev/ttyUSB2"
    export SERIAL_PORT_SPEEDS=19200,19200,9600
    export SERIAL_MEASURE_FLAGS=",,w1"

Measurement data
^^^^^^^^^^^^^^^^

.. list-table::
    :header-rows: 1
    :widths: 1, 3

    * - Name
      - Description
    * - ``DATA_NOISE_VERSION``
      - | 騒音データの形式バージョン。騒音の MQTT メッセージの ``data_version`` に使われます。
        | Format version of noise data. Used as ``data_version`` of noise MQTT messages.
    * - ``DATA_VIBRATION_VERSION``
      - | 振動データの形式バージョン。振動の MQTT メッセージの ``data_version`` に使われます。
        | Format version of vibration data. Used as ``data_version`` of vibration MQTT messages.
    * - ``DATA_WEATHER_VERSION``
      - | 気象データの形式バージョン。気象の MQTT メッセージの ``data_version`` に使われます。
        | Format version of weather data. Used as ``data_version`` of weather MQTT messages.

Local database (Redis)
^^^^^^^^^^^^^^^^^^^^^^

.. list-table::
    :header-rows: 1
    :widths: 1, 3

    * - Name
      - Description
    * - ``DB_PORT``
      - | Redis の接続待ち受けポート番号 (既定 6379)。
        | Listening port of Redis (default 6379).
    * - ``DB_PASSWORD``
      - | Redis の接続パスワード。``soshinki_redis.conf`` で設定したパスワードと一致させます。
        | Password for Redis. It must match the password set in ``soshinki_redis.conf``.

MQTT broker
^^^^^^^^^^^

| ``IOT_*`` は MQTT ブローカー (soshinki-backend) への接続設定です。
| ``IOT_*`` are the connection settings for the MQTT broker (soshinki-backend).

.. list-table::
    :header-rows: 1
    :widths: 1, 3

    * - Name
      - Description
    * - ``IOT_CLIENT_ID``
      - | MQTT ブローカーに対する端末のクライアント ID (必須)。端末ごとに一意にします。``{device_id}`` は ``APP_DEVICE_ID`` を小文字英数字化した値に置換されます (例: ``{device_id}-soshinki`` → ``skz00010-soshinki``)。
        | Client ID of the terminal for the MQTT broker (required). Make it unique for each terminal. ``{device_id}`` is replaced with ``APP_DEVICE_ID`` converted to lowercase alphanumerics (e.g. ``{device_id}-soshinki`` → ``skz00010-soshinki``).
    * - ``IOT_ENDPOINT_URI``
      - | MQTT ブローカーのホスト名 (必須)。
        | Host name of the MQTT broker (required).
    * - ``IOT_ENDPOINT_PORT``
      - | MQTT ブローカーのポート番号 (既定 8883)。
        | Port number of the MQTT broker (default 8883).
    * - ``IOT_CA_PATH``
      - | ルート CA 証明書のパス。**空文字を設定すると平文 TCP で接続します。** 未定義の場合は ``/home/soshinki/.config/iot/ISRG_Root_X1.pem`` が使われ、TLS で接続します。
        | Path of the root CA certificate. **If it is set to an empty string, the connection uses plain TCP.** If it is undefined, ``/home/soshinki/.config/iot/ISRG_Root_X1.pem`` is used and the connection uses TLS.
    * - ``IOT_CLIENT_CERT_PATH``
      - | クライアント証明書のパス。``IOT_CLIENT_KEY_PATH`` と両方設定すると相互 TLS (クライアント認証) になり、両方空ならサーバー認証のみの TLS になります。
        | Path of the client certificate. If both this and ``IOT_CLIENT_KEY_PATH`` are set, mutual TLS (client authentication) is used. If both are empty, TLS with server authentication only is used.
    * - ``IOT_CLIENT_KEY_PATH``
      - | クライアント秘密鍵のパス。
        | Path of the client private key.
    * - ``IOT_MQTT_USERNAME``
      - | MQTT 接続ユーザー名 (任意)。未定義の場合は匿名で接続します。
        | User name for the MQTT connection (optional). If undefined, the connection is anonymous.
    * - ``IOT_MQTT_PASSWORD``
      - | MQTT 接続パスワード (任意)。リポジトリにコミットしないでください。
        | Password for the MQTT connection (optional). Do not commit it to the repository.
    * - ``IOT_SUBSCRIBE_TOPIC``
      - | 購読 (Subscribe) するトピック。``{device_id}`` は ``device_id`` に置換されます。空の場合は購読しません。
        | Topic to subscribe. ``{device_id}`` is replaced with ``device_id``. If empty, nothing is subscribed.
    * - ``IOT_PUBLISH_TOPICS1``
      - | 騒音データの送信 (Publish) 先トピック。
        | Topic to publish noise data to.
    * - ``IOT_PUBLISH_TOPICS2``
      - | 振動データの送信 (Publish) 先トピック。
        | Topic to publish vibration data to.
    * - ``IOT_PUBLISH_TOPICS3``
      - | 気象データの送信 (Publish) 先トピック。
        | Topic to publish weather data to.

| 本番の soshinki-backend への接続は、TLS (ポート 8883、ルート CA は Let's Encrypt の ISRG Root X1) と、MQTT のユーザー名・パスワードによる認証で行います。ルート CA 証明書はリポジトリの ``terminal_setup/.config/iot/ISRG_Root_X1.pem`` にあります。
| The connection to the production soshinki-backend uses TLS (port 8883, with Let's Encrypt ISRG Root X1 as the root CA) and authentication with the MQTT user name and password. The root CA certificate is in ``terminal_setup/.config/iot/ISRG_Root_X1.pem`` of the repository.

Logging
^^^^^^^

.. list-table::
    :header-rows: 1
    :widths: 1, 3

    * - Name
      - Description
    * - ``RUST_LOG``
      - | ログレベル (``error``, ``warn``, ``info``, ``debug``, ``trace``)。``make run`` の既定値は ``debug`` です。
        | Log level (``error``, ``warn``, ``info``, ``debug``, ``trace``). The default for ``make run`` is ``debug``.

.. _section-configuration-args:

Command-line arguments
======================

| シリアルポートの設定は、起動引数でも指定できます。起動引数が与えられた場合は、環境変数 ``SERIAL_*`` より優先されます。
| The serial port settings can also be given as command-line arguments. If they are given, they take precedence over the ``SERIAL_*`` environment variables.

.. code-block:: text

    soshinki_fw <port_name>... <port_speed>... [<measure_flag>...]

- | 引数はスペースで区切り、ポート名 (1〜3 個)、ボーレート、計器フラグの順に並べます。数字で始まる最初の引数からがボーレートとみなされます。
  | Arguments are separated by spaces, in the order of port names (1 to 3), baud rates and measure flags. The arguments from the first one that starts with a digit are regarded as baud rates.
- | ボーレートが省略されたポートは 9600bps、計器フラグが省略されたポートは自動判別になります。
  | A port without a baud rate uses 9600bps, and a port without a measure flag uses automatic detection.
- | 計器フラグ ``-`` はフラグなし (自動判別) を意味します。
  | The measure flag ``-`` means no flag (automatic detection).

| ``make`` では ``ARGS`` 変数で起動引数を渡します。
| With ``make``, pass the arguments with ``ARGS`` variable.

.. code-block:: bash

    # one noise meter at 19200bps
    $ make run ARGS="/dev/ttyUSB0 19200"
    # noise meter and vibration meter at 19200bps, weather station at 9600bps with flag w1
    $ make run ARGS="/dev/ttyUSB0 /dev/ttyUSB1 /dev/ttyUSB2 19200 19200 9600 - - w1"

.. _section-configuration-make:

Make variables
==============

| ``make`` の変数はコマンドラインで上書きできます (例: ``make run RUST_LOG=info``)。
| The ``make`` variables can be overridden on the command line (e.g. ``make run RUST_LOG=info``).

.. list-table::
    :header-rows: 1
    :widths: 1, 1, 3

    * - Variable
      - Default
      - Description
    * - ``ARGS``
      - (empty)
      - | プログラムへ渡す起動引数。
        | Command-line arguments passed to the program.
    * - ``RUST_LOG``
      - ``debug``
      - | ログレベル。
        | Log level.
    * - ``ENV_FILE_DEBUG``
      - ``.env.debug``
      - | ``make run`` / ``make run-backend`` で読み込む環境変数定義ファイル。
        | Environment file read by ``make run`` / ``make run-backend``.
    * - ``ENV_FILE_RELEASE``
      - ``.env.release``
      - | ``make run-release`` で読み込む環境変数定義ファイル。
        | Environment file read by ``make run-release``.
    * - ``MQTT_HOST``
      - ``localhost``
      - | ``make run-backend`` の接続先 MQTT ブローカー。
        | MQTT broker host for ``make run-backend``.
    * - ``MQTT_PORT``
      - ``1883``
      - | ``make run-backend`` の接続先ポート (平文 TCP)。
        | MQTT broker port for ``make run-backend`` (plain TCP).
    * - ``CARGO``
      - ``mise exec -- cargo``
      - | 使用する ``cargo`` コマンド。mise を使わない環境では ``make CARGO=cargo ...`` とします。
        | ``cargo`` command to use. In an environment without mise, use ``make CARGO=cargo ...``.
    * - ``RASPI_TARGET``
      - ``armv7-unknown-linux-gnueabihf``
      - | Raspberry Pi 向けビルドのターゲット。
        | Build target for Raspberry Pi.
    * - ``RASPI_USER``
      - ``soshinki``
      - | Raspberry Pi のログインユーザー。
        | Login user of Raspberry Pi.
    * - ``RASPI_HOST``
      - ``sk000010``
      - | Raspberry Pi のホスト名。
        | Host name of Raspberry Pi.

.. _section-configuration-deviceid:

Device ID
=========

| 端末のデバイス ID は以下の規則で付けます。
| Device IDs of terminals follow the rules below.

.. list-table::
    :header-rows: 1
    :widths: 1, 2

    * - Device ID
      - Usage
    * - ``SKA*`` 〜 ``SKY*``
      - 本番端末 / Production terminals
    * - ``SKZ*``
      - 開発・試験端末 / Development and test terminals

| MQTT メッセージやトピック、soshinki-backend の API では、小文字のデバイス ID (例: ``skz00010``) が使われます。
| MQTT messages, topics and the soshinki-backend API use the lowercase device ID (e.g. ``skz00010``).

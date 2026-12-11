.. _chapter-overview:

========
Overview
========

.. _section-overview-system:

System Overview
===============

| Soshinki は、建設現場などに設置した騒音計・振動計・簡易気象計の計測データを収集・管理する IoT システムです。
| Soshinki is an IoT system that collects and manages measurement data from noise meters, vibration meters and weather stations installed at construction sites and other places.

| システムは以下の 2 つのソフトウェアで構成されます。
| The system consists of the following two pieces of software.

.. list-table::
    :header-rows: 1
    :widths: 1, 3

    * - Software
      - Role
    * - soshinki-firmware
      - | 端末 (Raspberry Pi 4 Model B) 上で 24 時間稼働し、シリアル接続された計器から計測データを取得して、MQTT クライアントとしてサーバーへ送信します (本ドキュメントの対象)。
        | Runs 24/7 on the terminal (Raspberry Pi 4 Model B), acquires measurement data from the serially connected measures and sends it to the server as an MQTT client (the subject of this document).
    * - soshinki-backend
      - | MQTT ブローカーとして端末からの計測データを受信してデータベースへ保存し、フロントエンド向けに WebSocket (リアルタイムデータ) と RESTful API (集計データ) を提供します。
        | Receives measurement data from terminals as an MQTT broker, stores it in a database, and provides a WebSocket interface (realtime data) and a RESTful API (aggregated data) for frontends.

.. code-block:: text

    [Terminal: Raspberry Pi 4 Model B]

      Noise meter -------+
      Vibration meter ---+--(serial)--> soshinki-firmware (+ Redis)
      Weather station ---+                      |
                                                | MQTT over TLS (port 8883)
                                                v
    [Server: soshinki-backend]
                                     Mosquitto (MQTT broker)
                                        |               |
                                        v               v
                                     ingest        api: WebSocket /ws -----+
                                        |                                   |
                                        v                                   v
                                   TimescaleDB --> api: REST API /api/* --> Frontend

.. _section-overview-firmware:

What soshinki-firmware does
===========================

1. | 起動時に、指定されたシリアルポートをスキャンし、接続されている計器の種類 (メーカー・モデル) を自動判別します。
   | At startup, it scans the given serial ports and automatically detects the type (vendor and model) of each connected measure.
2. | 計器から :ref:`最小計測単位時間 <chapter-measureparameters>` ごとに計測データを取得し、端末上の Redis に一時保存します。
   | It acquires measurement data from each measure every :ref:`minimum measurement unit time <chapter-measureparameters>` and stores it temporarily in Redis on the terminal.
3. | :ref:`最小集計単位時間 <chapter-measureparameters>` ごとにデータをまとめ、JSON 形式の MQTT メッセージとしてサーバーへ送信 (Publish) します。
   | Every :ref:`minimum aggregate unit time <chapter-measureparameters>`, it bundles the data and publishes it to the server as an MQTT message in JSON format.

| 1 台の端末に接続できる計器は最大 3 台です (通常は騒音計・振動計・簡易気象計を 1 台ずつ)。
| Up to 3 measures can be connected to one terminal (usually one noise meter, one vibration meter and one weather station).

.. _section-overview-dataflow:

Data flow for frontend developers
=================================

| フロントエンドは端末と直接通信しません。端末が送信したデータは soshinki-backend を経由して取得します。
| Frontends do not communicate with terminals directly. They get the data sent by terminals through soshinki-backend.

.. list-table::
    :header-rows: 1
    :widths: 1, 1, 2

    * - Category
      - Message sent by terminal
      - Typical interval
    * - noise
      - ``data_chunk`` (array of 1-second entries)
      - 10 seconds (RION) / about 12 seconds (ACO)
    * - vibration
      - ``data_chunk`` (array of 1-second entries)
      - 10 seconds (RION) / about 12 seconds (ACO)
    * - weather
      - ``data_sum`` (aggregated values)
      - 64 seconds

| 騒音・振動の集計値 (平均・最大・最小・時間率レベルなど) は端末からは送信されず、soshinki-backend が ``data_chunk`` から計算します。WebSocket と RESTful API の詳細は soshinki-backend のドキュメントを参照してください。
| Aggregated values of noise and vibration (average, maximum, minimum, percentile levels, etc.) are not sent by terminals; soshinki-backend calculates them from ``data_chunk``. For details of the WebSocket interface and the RESTful API, see the soshinki-backend documentation.

| 端末が送信するメッセージの形式は :ref:`MQTT Messages <chapter-mqttmessages>` を参照してください。
| For the format of the messages sent by terminals, see :ref:`MQTT Messages <chapter-mqttmessages>`.

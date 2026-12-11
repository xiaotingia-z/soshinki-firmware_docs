.. _chapter-interface:

=========
Interface
=========

| soshinki-firmware は MQTT クライアントとして soshinki-backend の MQTT ブローカーへ接続し、計測データを JSON 形式のメッセージで送信 (Publish) します。
| soshinki-firmware connects to the MQTT broker of soshinki-backend as an MQTT client, and publishes measurement data as messages in JSON format.

.. _section-interface-mqtttopics:

MQTT Topics
===========

.. list-table::
    :header-rows: 1
    :widths: 2, 1, 3

    * - Topic
      - Pub/Sub
      - Description
    * - questar/soshinki/noise/data_measure
      - Publish
      - | 騒音計測データ (:ref:`noise*/chunk <section-mqttmessages-noise>`) の送信先
        | Destination of noise measurement data (:ref:`noise*/chunk <section-mqttmessages-noise>`)
    * - questar/soshinki/vibration/data_measure
      - Publish
      - | 振動計測データ (:ref:`vibration*/chunk <section-mqttmessages-vibration>`) の送信先
        | Destination of vibration measurement data (:ref:`vibration*/chunk <section-mqttmessages-vibration>`)
    * - questar/soshinki/weather/data_measure
      - Publish
      - | 気象計測データ (:ref:`weather1/sum <section-mqttmessages-weather>`) の送信先
        | Destination of weather measurement data (:ref:`weather1/sum <section-mqttmessages-weather>`)
    * - questar/soshinki/{device_id}/commands/request/json
      - Subscribe
      - | 端末へのコマンド要求の受信用 (将来の拡張用。現在は受信したメッセージをログに出力するだけです)。``{device_id}`` は小文字のデバイス ID (例: ``skz00010``) に置換されます。
        | For receiving command requests to the terminal (reserved for future use; currently received messages are only logged). ``{device_id}`` is replaced with the lowercase device ID (e.g. ``skz00010``).

| 送信先トピックは、すべての端末で共通です。送信元の端末は、メッセージ本文の ``device_id`` で識別します。
| The publish topics are common to all terminals. The sender terminal is identified by ``device_id`` in the message body.

| トピックは環境変数 ``IOT_PUBLISH_TOPICS1`` 〜 ``IOT_PUBLISH_TOPICS3`` と ``IOT_SUBSCRIBE_TOPIC`` で変更できます (:ref:`Configuration <section-configuration-envvars>` を参照)。
| The topics can be changed with the environment variables ``IOT_PUBLISH_TOPICS1`` to ``IOT_PUBLISH_TOPICS3`` and ``IOT_SUBSCRIBE_TOPIC`` (see :ref:`Configuration <section-configuration-envvars>`).

.. tip::

    | すべての計測データを購読するには、ワイルドカードを使ったトピックフィルタ ``questar/soshinki/+/data_measure`` を使います (soshinki-backend の取り込みサービスもこのフィルタを使っています)。
    | To subscribe to all measurement data, use the topic filter with a wildcard ``questar/soshinki/+/data_measure`` (the ingest service of soshinki-backend also uses this filter).

.. _section-interface-connection:

MQTT Connection
===============

.. list-table::
    :header-rows: 1
    :widths: 1, 3

    * - Item
      - Value
    * - Protocol
      - MQTT 3.1.1
    * - Transport
      - | TLS (ポート 8883、サーバー認証。ルート CA は Let's Encrypt ISRG Root X1)。設定により平文 TCP や相互 TLS も使用可能。
        | TLS (port 8883, server authentication with Let's Encrypt ISRG Root X1 as the root CA). Plain TCP or mutual TLS can also be used by configuration.
    * - Authentication
      - | MQTT のユーザー名・パスワード
        | MQTT user name and password
    * - Client ID
      - | ``IOT_CLIENT_ID`` (例: ``skz00010-soshinki``)
        | ``IOT_CLIENT_ID`` (e.g. ``skz00010-soshinki``)
    * - QoS
      - 1 (at least once) for both Publish and Subscribe
    * - Retain
      - false
    * - Keep alive
      - 10 seconds
    * - Reconnection
      - | 接続が切れた場合は 5 秒ごとに再接続を試みます。
        | Retries to connect every 5 seconds when disconnected.

.. note::

    | QoS 1 のため、同じメッセージが重複して届くことがあります。メッセージは (``device_id``, ``session_id``, ``device_data_type``, ``data_no``) の組で一意に識別できます (soshinki-backend はこの組で重複を除去しています)。
    | Because of QoS 1, the same message may be delivered more than once. A message is uniquely identified by the combination of (``device_id``, ``session_id``, ``device_data_type``, ``data_no``) (soshinki-backend removes duplicates by this combination).

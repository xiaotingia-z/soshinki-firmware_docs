.. _chapter-commondefinition:

=================
Common Definition
=================

.. _section-commondefinition-devicetype:

Device Type
===========

| MQTT メッセージの ``device_data_type`` の前半部分 (``/`` より前) に入る、計器種別を表す文字列です。
| The string that represents the measure type, used as the first part (before ``/``) of ``device_data_type`` in MQTT messages.

.. list-table::
    :header-rows: 1
    :widths: 1, 2, 1

    * - Type String
      - Vendor/Model
      - Category
    * - noise1
      - リオン [RION] NL-42A (NL-52A)
      - noise
    * - noise2
      - リオン [RION] NL-43 (NL-53)
      - noise
    * - noise4
      - アコー [ACO] TYPE3666 内蔵騒音計

        Noise measure built-in unit
      - noise
    * - vibration1
      - リオン [RION] VM-55
      - vibration
    * - vibration2
      - リオン [RION] VM-57
      - vibration
    * - vibration4
      - アコー [ACO] TYPE3666 内蔵振動計

        Vibration measure built-in unit
      - vibration
    * - weather1
      - misol Weather Station WH24C
      - weather

.. _section-commondefinition-datatype:

Data Type
=========

| MQTT メッセージの ``device_data_type`` の後半部分 (``/`` より後) に入る、データ種別を表す文字列です。
| The string that represents the data type, used as the second part (after ``/``) of ``device_data_type`` in MQTT messages.

.. list-table::
    :header-rows: 1
    :widths: 1, 2, 1

    * - Type String
      - Description
      - Sent for
    * - chunk
      - 最小集計単位時間内に収集した、最小計測単位時間ごとの計測データ

        Measurement data collected every minimum measurement unit time within the minimum aggregate unit time
      - noise, vibration
    * - sum
      - 最小集計単位時間内の計測データの集計値

        Aggregated values of the measurement data within the minimum aggregate unit time
      - weather

| 例えば、リオン NL-42A の計測データは ``noise1/chunk``、misol WH24C の計測データは ``weather1/sum`` となります。
| For example, the measurement data of RION NL-42A is ``noise1/chunk``, and that of misol WH24C is ``weather1/sum``.

.. note::

    | 騒音・振動の ``sum`` (集計値) は端末からは送信されません。soshinki-backend が ``chunk`` から計算し、WebSocket で ``noise1/sum`` などとして配信します。
    | ``sum`` (aggregated values) of noise and vibration is not sent by terminals. soshinki-backend calculates it from ``chunk`` and delivers it over WebSocket as ``noise1/sum`` and so on.

.. _section-commondefinition-datakey:

Data Key
========

| MQTT メッセージの ``data_key`` に入る、計測データの取得に使用した計器固有のコマンドを表す文字列です。
| The string in ``data_key`` of MQTT messages, which represents the measure-specific command used to acquire the measurement data.

.. list-table::
    :header-rows: 1
    :widths: 1, 2

    * - Key String
      - Measures
    * - dod
      - リオン [RION] NL-42A / NL-52A / NL-43 / NL-53 / VM-55 / VM-57
    * - as
      - アコー [ACO] TYPE3666
    * - wh
      - misol Weather Station WH24C

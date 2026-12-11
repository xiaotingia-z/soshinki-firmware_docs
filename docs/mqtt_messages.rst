.. _chapter-mqttmessages:

=============
MQTT Messages
=============

| 本章では、soshinki-firmware が送信 (Publish) する MQTT メッセージの形式を説明します。メッセージ本文は UTF-8 の JSON オブジェクトです。
| This chapter describes the format of the MQTT messages that soshinki-firmware publishes. The message body is a JSON object in UTF-8.

.. list-table::
    :header-rows: 1
    :widths: 2, 2, 1, 2

    * - device_data_type
      - Measures
      - Payload
      - Topic
    * - :ref:`noise1/chunk <section-mqttmessages-noise1>`
      - リオン [RION] NL-42A, リオン [RION] NL-52A
      - ``data_chunk``
      - questar/soshinki/noise/data_measure
    * - :ref:`noise2/chunk <section-mqttmessages-noise2>`
      - リオン [RION] NL-43, リオン [RION] NL-53
      - ``data_chunk``
      - questar/soshinki/noise/data_measure
    * - :ref:`noise4/chunk <section-mqttmessages-noise4>`
      - アコー [ACO] TYPE3666 内蔵騒音計
      - ``data_chunk``
      - questar/soshinki/noise/data_measure
    * - :ref:`vibration1/chunk <section-mqttmessages-vibration1>`
      - リオン [RION] VM-55
      - ``data_chunk``
      - questar/soshinki/vibration/data_measure
    * - :ref:`vibration2/chunk <section-mqttmessages-vibration2>`
      - リオン [RION] VM-57
      - ``data_chunk``
      - questar/soshinki/vibration/data_measure
    * - :ref:`vibration4/chunk <section-mqttmessages-vibration4>`
      - アコー [ACO] TYPE3666 内蔵振動計
      - ``data_chunk``
      - questar/soshinki/vibration/data_measure
    * - :ref:`weather1/sum <section-mqttmessages-weather1>`
      - misol Weather Station WH24C
      - ``data_sum``
      - questar/soshinki/weather/data_measure

.. _section-mqttmessages-common:

Common Items
============

| すべてのメッセージは、以下の共通項目と、計器の種類に応じた ``data_chunk`` または ``data_sum`` を持ちます。
| Every message has the following common items, and ``data_chunk`` or ``data_sum`` depending on the measure type.

.. list-table::
    :header-rows: 1
    :widths: 1, 1, 3

    * - Name
      - Type
      - Description
    * - device_id
      - string
      - | 送信元端末の固有デバイス ID (小文字英数字。例: ``skz00010``)
        | Unique device ID of the terminal which sent this data (lowercase alphanumerics, e.g. ``skz00010``)
    * - session_id
      - string
      - | 端末のファームウェア起動ごとに生成される ID (UUID v7)。同じ起動中に送信されたメッセージは同じ値になる
        | ID generated each time the firmware starts on the terminal (UUID v7). Messages sent during the same run have the same value
    * - device_data_type
      - string
      - | :ref:`計器種別 <section-commondefinition-devicetype>` と :ref:`データ種別 <section-commondefinition-datatype>` を ``/`` でつないだ文字列 (例: ``noise1/chunk``)
        | The :ref:`device type <section-commondefinition-devicetype>` and the :ref:`data type <section-commondefinition-datatype>` joined with ``/`` (e.g. ``noise1/chunk``)
    * - data_version
      - string
      - | データ形式のバージョン。データ形式が部分的に変更された場合に本値が更新される (現在 ``20261028``)
        | Version of the data format. This value is updated when the data format is partially changed (currently ``20261028``)
    * - data_no
      - number
      - | メッセージに含まれる最初の計測データの順序番号。ファームウェア起動後の計測開始時に 1 から始まり、メッセージごとに最小集計単位時間あたりの計測データ数だけ増加していく (例: 1, 11, 21, ...)
        | Sequential number of the first measurement data in this message. Starts at 1 when measurement starts after the firmware starts, and increases by the number of measurement data per minimum aggregate unit time with each message (e.g. 1, 11, 21, ...)
    * - data_key
      - string
      - | 計測データの取得に使用した計器固有のコマンド (:ref:`Data Key <section-commondefinition-datakey>`)
        | Measure-specific command used to acquire this measurement data (:ref:`Data Key <section-commondefinition-datakey>`)
    * - data_aux
      - array<string>
      - | データに関する補足情報。現在は計器のメーカー名とモデル名 (例: ``RION NL-42A``) が格納される
        | Auxiliary information about this data. Currently stores the vendor and model names of the measure (e.g. ``RION NL-42A``)
    * - data_chunk
      - array<object>
      - | :ref:`最小計測単位 <chapter-measureparameters>` ごとの計測データ (エントリ) の配列。騒音・振動のメッセージだけに含まれる
        | Array of measurement data (entries) for each :ref:`minimum measurement unit <chapter-measureparameters>`. Included only in noise and vibration messages
    * - data_sum
      - object
      - | :ref:`最小集計単位 <chapter-measureparameters>` の集計値。気象のメッセージだけに含まれる
        | Aggregated values for the :ref:`minimum aggregate unit <chapter-measureparameters>`. Included only in weather messages

.. note::

    | ``data_no`` はファームウェアの再起動で 1 に戻ります。メッセージを一意に識別するには (``device_id``, ``session_id``, ``device_data_type``, ``data_no``) の組を使ってください。
    | ``data_no`` returns to 1 when the firmware restarts. To identify a message uniquely, use the combination of (``device_id``, ``session_id``, ``device_data_type``, ``data_no``).

.. note::

    | 計器から値を取得できなかった項目は、``null`` ではなく項目ごと省略されます。フロントエンドでは、項目が存在しない場合を考慮してください。
    | An item whose value could not be acquired from the measure is omitted entirely, not set to ``null``. Frontends should handle the case where an item does not exist.

.. note::

    | 時刻はすべてミリ秒単位の UNIX 時刻 (UTC) で、端末の時計に基づきます。表示する際は、フロントエンド側で現地時刻に変換してください。
    | All times are UNIX times in milliseconds (UTC), based on the clock of the terminal. Convert them to local time on the frontend side when displaying them.

| 以下の例はすべて、同じ端末・同じ起動 (``session_id``) で最初に送信されたメッセージ (``data_no`` = 1) です。
| All the examples below are the first messages (``data_no`` = 1) sent by the same terminal in the same run (``session_id``).


.. _section-mqttmessages-noise:

Noise messages
==============

| 騒音計のメッセージ
| Messages from noise meters

| 騒音・振動のメッセージは ``data_chunk`` だけを持ちます。平均値・最大値・最小値・時間率レベルなどの集計値は soshinki-backend が ``data_chunk`` から計算します。
| Noise and vibration messages have only ``data_chunk``. Aggregated values such as average, maximum, minimum and percentile levels are calculated by soshinki-backend from ``data_chunk``.

.. _section-mqttmessages-noise1:

noise1/chunk
------------

*Target Measures*

- リオン [RION] NL-42A
- リオン [RION] NL-52A

*Destination Topic*

questar/soshinki/noise/data_measure

*Example*

.. code-block:: json

    {
      "device_id": "skz00010",
      "session_id": "01a200c3-ed50-7d41-9b2a-3f6c1e8d0a57",
      "device_data_type": "noise1/chunk",
      "data_version": "20261028",
      "data_no": 1,
      "data_key": "dod",
      "data_aux": [
        "RION NL-42A"
      ],
      "data_chunk": [
        {
          "timestamp": 1795309637558,
          "Lp": 63.3,
          "Leq": 63.3,
          "LE": 63.3,
          "L50": 66.8
        },
        {
          "timestamp": 1795309638559,
          "Lp": 65.9,
          "Leq": 64.8,
          "LE": 67.8,
          "L50": 65.8
        },
        {
          "timestamp": 1795309639561,
          "Lp": 65.6,
          "Leq": 65.1,
          "LE": 69.9,
          "L50": 66.8
        },
        {
          "timestamp": 1795309640562,
          "Lp": 45.0,
          "Leq": 63.8,
          "LE": 69.8,
          "L50": 65.8
        },
        {
          "timestamp": 1795309641563,
          "Lp": 72.6,
          "Leq": 67.5,
          "LE": 74.5,
          "L50": 66.5
        },
        {
          "timestamp": 1795309642566,
          "Lp": 61.3,
          "Leq": 66.9,
          "LE": 74.7,
          "L50": 66.3
        },
        {
          "timestamp": 1795309643568,
          "Lp": 68.2,
          "Leq": 67.1,
          "LE": 75.6,
          "L50": 66.3
        },
        {
          "timestamp": 1795309644567,
          "Lp": 63.1,
          "Leq": 66.8,
          "LE": 75.8,
          "L50": 65.9
        },
        {
          "timestamp": 1795309645569,
          "Lp": 74.1,
          "Leq": 68.5,
          "LE": 78.0,
          "L50": 66.3
        },
        {
          "timestamp": 1795309646570,
          "Lp": 73.9,
          "Leq": 69.5,
          "LE": 79.5,
          "L50": 67.0
        }
      ]
    }

*data_chunk Entry Items*

| ``data_chunk`` の各エントリは :ref:`最小計測単位時間 <section-measureparameters-noise>` ごとの計測データです。共通項目は :ref:`Common Items <section-mqttmessages-common>` を参照してください。
| Each entry of ``data_chunk`` is the measurement data for each :ref:`minimum measurement unit time <section-measureparameters-noise>`. For the common items, see :ref:`Common Items <section-mqttmessages-common>`.

.. list-table::
    :header-rows: 1
    :widths: 1, 1, 3

    * - Name
      - Type
      - Description
    * - timestamp
      - number
      - | 計測データの取得時刻。ミリ秒単位の UNIX 時刻 (UTC)
        | Time at which this data entry was acquired. UNIX time in milliseconds (UTC)
    * - Lp
      - number
      - | 計測データ取得時の騒音レベル (瞬時値) [dB]
        | Sound level (instantaneous value) at the time this data entry was acquired [dB]
    * - Leq
      - number
      - | 計器が演算した等価騒音レベル [dB]
        | Equivalent continuous sound level calculated by the measure [dB]
    * - LE
      - number
      - | 計器が演算した単発騒音暴露レベル [dB]
        | Sound exposure level calculated by the measure [dB]
    * - L50
      - number
      - | 計器が演算した時間率騒音レベル L50 (中央値) [dB]
        | Percentile sound level L50 (median) calculated by the measure [dB]

.. _section-mqttmessages-noise2:

noise2/chunk
------------

*Target Measures*

- リオン [RION] NL-43
- リオン [RION] NL-53

*Destination Topic*

questar/soshinki/noise/data_measure

*Example*

.. code-block:: json

    {
      "device_id": "skz00010",
      "session_id": "01a200c3-ed50-7d41-9b2a-3f6c1e8d0a57",
      "device_data_type": "noise2/chunk",
      "data_version": "20261028",
      "data_no": 1,
      "data_key": "dod",
      "data_aux": [
        "RION NL-43"
      ],
      "data_chunk": [
        {
          "timestamp": 1795311677927,
          "Lp": 70.5,
          "Leq": 70.5,
          "LE": 70.5,
          "L50": 73.9
        },
        {
          "timestamp": 1795311678994,
          "Lp": 76.6,
          "Leq": 74.5,
          "LE": 77.5,
          "L50": 73.9
        },
        {
          "timestamp": 1795311679932,
          "Lp": 78.6,
          "Leq": 76.3,
          "LE": 81.1,
          "L50": 73.9
        },
        {
          "timestamp": 1795311680934,
          "Lp": 74.5,
          "Leq": 76.0,
          "LE": 82.0,
          "L50": 75.1
        },
        {
          "timestamp": 1795311681935,
          "Lp": 75.0,
          "Leq": 75.8,
          "LE": 82.8,
          "L50": 75.2
        },
        {
          "timestamp": 1795311682936,
          "Lp": 77.4,
          "Leq": 76.1,
          "LE": 83.9,
          "L50": 75.3
        },
        {
          "timestamp": 1795311683938,
          "Lp": 76.6,
          "Leq": 76.2,
          "LE": 84.7,
          "L50": 75.5
        },
        {
          "timestamp": 1795311684938,
          "Lp": 72.9,
          "Leq": 75.9,
          "LE": 84.9,
          "L50": 75.5
        },
        {
          "timestamp": 1795311685942,
          "Lp": 73.1,
          "Leq": 75.6,
          "LE": 85.1,
          "L50": 75.6
        },
        {
          "timestamp": 1795311686944,
          "Lp": 75.2,
          "Leq": 75.6,
          "LE": 85.6,
          "L50": 75.7
        }
      ]
    }

*data_chunk Entry Items*

| ``data_chunk`` の各エントリは :ref:`最小計測単位時間 <section-measureparameters-noise>` ごとの計測データです。共通項目は :ref:`Common Items <section-mqttmessages-common>` を参照してください。
| Each entry of ``data_chunk`` is the measurement data for each :ref:`minimum measurement unit time <section-measureparameters-noise>`. For the common items, see :ref:`Common Items <section-mqttmessages-common>`.

.. list-table::
    :header-rows: 1
    :widths: 1, 1, 3

    * - Name
      - Type
      - Description
    * - timestamp
      - number
      - | 計測データの取得時刻。ミリ秒単位の UNIX 時刻 (UTC)
        | Time at which this data entry was acquired. UNIX time in milliseconds (UTC)
    * - Lp
      - number
      - | 計測データ取得時の騒音レベル (瞬時値) [dB]
        | Sound level (instantaneous value) at the time this data entry was acquired [dB]
    * - Leq
      - number
      - | 計器が演算した等価騒音レベル [dB]
        | Equivalent continuous sound level calculated by the measure [dB]
    * - LE
      - number
      - | 計器が演算した単発騒音暴露レベル [dB]
        | Sound exposure level calculated by the measure [dB]
    * - L50
      - number
      - | 計器が演算した時間率騒音レベル L50 (中央値) [dB]
        | Percentile sound level L50 (median) calculated by the measure [dB]

.. _section-mqttmessages-noise4:

noise4/chunk
------------

*Target Measures*

- | アコー [ACO] TYPE3666 内蔵騒音計
  | Noise measure built-in unit

*Destination Topic*

questar/soshinki/noise/data_measure

*Example*

.. code-block:: json

    {
      "device_id": "skz00010",
      "session_id": "01a200c3-ed50-7d41-9b2a-3f6c1e8d0a57",
      "device_data_type": "noise4/chunk",
      "data_version": "20261028",
      "data_no": 1,
      "data_key": "as",
      "data_aux": [
        "ACO TYPE3666"
      ],
      "data_chunk": [
        {
          "timestamp": 1795310311920,
          "Lp": 59.3
        },
        {
          "timestamp": 1795310312959,
          "Lp": 66.7
        },
        {
          "timestamp": 1795310313936,
          "Lp": 62.8
        },
        {
          "timestamp": 1795310314910,
          "Lp": 67.6
        },
        {
          "timestamp": 1795310315955,
          "Lp": 62.4
        },
        {
          "timestamp": 1795310316924,
          "Lp": 58.1
        },
        {
          "timestamp": 1795310317898,
          "Lp": 61.1
        },
        {
          "timestamp": 1795310318933,
          "Lp": 53.0
        },
        {
          "timestamp": 1795310319908,
          "Lp": 46.1
        },
        {
          "timestamp": 1795310320945,
          "Lp": 50.6
        },
        {
          "timestamp": 1795310321919,
          "Lp": 53.3
        },
        {
          "timestamp": 1795310322894,
          "Lp": 61.0
        }
      ]
    }

*data_chunk Entry Items*

| ``data_chunk`` の各エントリは :ref:`最小計測単位時間 <section-measureparameters-noise>` ごとの計測データです。共通項目は :ref:`Common Items <section-mqttmessages-common>` を参照してください。
| Each entry of ``data_chunk`` is the measurement data for each :ref:`minimum measurement unit time <section-measureparameters-noise>`. For the common items, see :ref:`Common Items <section-mqttmessages-common>`.

.. list-table::
    :header-rows: 1
    :widths: 1, 1, 3

    * - Name
      - Type
      - Description
    * - timestamp
      - number
      - | 計測データの取得時刻。ミリ秒単位の UNIX 時刻 (UTC)
        | Time at which this data entry was acquired. UNIX time in milliseconds (UTC)
    * - Lp
      - number
      - | 計測データ取得時の騒音レベル (瞬時値) [dB]
        | Sound level (instantaneous value) at the time this data entry was acquired [dB]

.. _section-mqttmessages-vibration:

Vibration messages
==================

| 振動計のメッセージ
| Messages from vibration meters

| 騒音・振動のメッセージは ``data_chunk`` だけを持ちます。平均値・最大値・最小値・時間率レベルなどの集計値は soshinki-backend が ``data_chunk`` から計算します。
| Noise and vibration messages have only ``data_chunk``. Aggregated values such as average, maximum, minimum and percentile levels are calculated by soshinki-backend from ``data_chunk``.

.. _section-mqttmessages-vibration1:

vibration1/chunk
----------------

*Target Measures*

- リオン [RION] VM-55

*Destination Topic*

questar/soshinki/vibration/data_measure

*Example*

.. code-block:: json

    {
      "device_id": "skz00010",
      "session_id": "01a200c3-ed50-7d41-9b2a-3f6c1e8d0a57",
      "device_data_type": "vibration1/chunk",
      "data_version": "20261028",
      "data_no": 1,
      "data_key": "dod",
      "data_aux": [
        "RION VM-55"
      ],
      "data_chunk": [
        {
          "timestamp": 1795309828139,
          "Lv": 68.5,
          "Lveq": 68.5,
          "L50": 71.1
        },
        {
          "timestamp": 1795309829142,
          "Lv": 69.7,
          "Lveq": 69.1,
          "L50": 71.7
        },
        {
          "timestamp": 1795309830144,
          "Lv": 74.3,
          "Lveq": 71.6,
          "L50": 71.1
        },
        {
          "timestamp": 1795309831145,
          "Lv": 72.1,
          "Lveq": 71.7,
          "L50": 71.5
        },
        {
          "timestamp": 1795309832147,
          "Lv": 72.9,
          "Lveq": 72.0,
          "L50": 71.5
        },
        {
          "timestamp": 1795309833148,
          "Lv": 72.1,
          "Lveq": 72.0,
          "L50": 71.5
        },
        {
          "timestamp": 1795309834150,
          "Lv": 67.5,
          "Lveq": 71.6,
          "L50": 71.3
        },
        {
          "timestamp": 1795309835152,
          "Lv": 61.9,
          "Lveq": 71.1,
          "L50": 70.9
        },
        {
          "timestamp": 1795309836152,
          "Lv": 55.4,
          "Lveq": 70.6,
          "L50": 70.5
        },
        {
          "timestamp": 1795309837154,
          "Lv": 49.0,
          "Lveq": 70.1,
          "L50": 70.0
        }
      ]
    }

*data_chunk Entry Items*

| ``data_chunk`` の各エントリは :ref:`最小計測単位時間 <section-measureparameters-vibration>` ごとの計測データです。共通項目は :ref:`Common Items <section-mqttmessages-common>` を参照してください。
| Each entry of ``data_chunk`` is the measurement data for each :ref:`minimum measurement unit time <section-measureparameters-vibration>`. For the common items, see :ref:`Common Items <section-mqttmessages-common>`.

.. list-table::
    :header-rows: 1
    :widths: 1, 1, 3

    * - Name
      - Type
      - Description
    * - timestamp
      - number
      - | 計測データの取得時刻。ミリ秒単位の UNIX 時刻 (UTC)
        | Time at which this data entry was acquired. UNIX time in milliseconds (UTC)
    * - Lv
      - number
      - | 計測データ取得時の Z 軸 (鉛直方向) 振動レベル (瞬時値) [dB]
        | Vibration level of Z axis (vertical) (instantaneous value) at the time this data entry was acquired [dB]
    * - Lveq
      - number
      - | 計器が演算した Z 軸の等価振動レベル [dB]
        | Equivalent continuous vibration level of Z axis calculated by the measure [dB]
    * - L50
      - number
      - | 計器が演算した Z 軸の時間率振動レベル L50 (中央値) [dB]
        | Percentile vibration level L50 (median) of Z axis calculated by the measure [dB]

.. _section-mqttmessages-vibration2:

vibration2/chunk
----------------

*Target Measures*

- リオン [RION] VM-57

*Destination Topic*

questar/soshinki/vibration/data_measure

*Example*

.. code-block:: json

    {
      "device_id": "skz00010",
      "session_id": "01a200c3-ed50-7d41-9b2a-3f6c1e8d0a57",
      "device_data_type": "vibration2/chunk",
      "data_version": "20261028",
      "data_no": 1,
      "data_key": "dod",
      "data_aux": [
        "RION VM-57"
      ],
      "data_chunk": [
        {
          "timestamp": 1795309828139,
          "Lv": 68.5,
          "Lveq": 68.5,
          "L50": 71.1
        },
        {
          "timestamp": 1795309829142,
          "Lv": 69.7,
          "Lveq": 69.1,
          "L50": 71.7
        },
        {
          "timestamp": 1795309830144,
          "Lv": 74.3,
          "Lveq": 71.6,
          "L50": 71.1
        },
        {
          "timestamp": 1795309831145,
          "Lv": 72.1,
          "Lveq": 71.7,
          "L50": 71.5
        },
        {
          "timestamp": 1795309832147,
          "Lv": 72.9,
          "Lveq": 72.0,
          "L50": 71.5
        },
        {
          "timestamp": 1795309833148,
          "Lv": 72.1,
          "Lveq": 72.0,
          "L50": 71.5
        },
        {
          "timestamp": 1795309834150,
          "Lv": 67.5,
          "Lveq": 71.6,
          "L50": 71.3
        },
        {
          "timestamp": 1795309835152,
          "Lv": 61.9,
          "Lveq": 71.1,
          "L50": 70.9
        },
        {
          "timestamp": 1795309836152,
          "Lv": 55.4,
          "Lveq": 70.6,
          "L50": 70.5
        },
        {
          "timestamp": 1795309837154,
          "Lv": 49.0,
          "Lveq": 70.1,
          "L50": 70.0
        }
      ]
    }

*data_chunk Entry Items*

| ``data_chunk`` の各エントリは :ref:`最小計測単位時間 <section-measureparameters-vibration>` ごとの計測データです。共通項目は :ref:`Common Items <section-mqttmessages-common>` を参照してください。
| Each entry of ``data_chunk`` is the measurement data for each :ref:`minimum measurement unit time <section-measureparameters-vibration>`. For the common items, see :ref:`Common Items <section-mqttmessages-common>`.

.. list-table::
    :header-rows: 1
    :widths: 1, 1, 3

    * - Name
      - Type
      - Description
    * - timestamp
      - number
      - | 計測データの取得時刻。ミリ秒単位の UNIX 時刻 (UTC)
        | Time at which this data entry was acquired. UNIX time in milliseconds (UTC)
    * - Lv
      - number
      - | 計測データ取得時の Z 軸 (鉛直方向) 振動レベル (瞬時値) [dB]
        | Vibration level of Z axis (vertical) (instantaneous value) at the time this data entry was acquired [dB]
    * - Lveq
      - number
      - | 計器が演算した Z 軸の等価振動レベル [dB]
        | Equivalent continuous vibration level of Z axis calculated by the measure [dB]
    * - L50
      - number
      - | 計器が演算した Z 軸の時間率振動レベル L50 (中央値) [dB]
        | Percentile vibration level L50 (median) of Z axis calculated by the measure [dB]

.. _section-mqttmessages-vibration4:

vibration4/chunk
----------------

*Target Measures*

- | アコー [ACO] TYPE3666 内蔵振動計
  | Vibration measure built-in unit

*Destination Topic*

questar/soshinki/vibration/data_measure

*Example*

.. code-block:: json

    {
      "device_id": "skz00010",
      "session_id": "01a200c3-ed50-7d41-9b2a-3f6c1e8d0a57",
      "device_data_type": "vibration4/chunk",
      "data_version": "20261028",
      "data_no": 1,
      "data_key": "as",
      "data_aux": [
        "ACO TYPE3666"
      ],
      "data_chunk": [
        {
          "timestamp": 1795309200000,
          "Lv": 26.9
        },
        {
          "timestamp": 1795309201008,
          "Lv": 27.3
        },
        {
          "timestamp": 1795309202015,
          "Lv": 26.1
        },
        {
          "timestamp": 1795309202960,
          "Lv": 27.3
        },
        {
          "timestamp": 1795309203968,
          "Lv": 26.4
        },
        {
          "timestamp": 1795309204976,
          "Lv": 26.7
        },
        {
          "timestamp": 1795309205984,
          "Lv": 26.0
        },
        {
          "timestamp": 1795309206992,
          "Lv": 26.3
        },
        {
          "timestamp": 1795309208000,
          "Lv": 26.2
        },
        {
          "timestamp": 1795309209007,
          "Lv": 26.4
        },
        {
          "timestamp": 1795309210015,
          "Lv": 26.6
        },
        {
          "timestamp": 1795309210959,
          "Lv": 26.5
        }
      ]
    }

*data_chunk Entry Items*

| ``data_chunk`` の各エントリは :ref:`最小計測単位時間 <section-measureparameters-vibration>` ごとの計測データです。共通項目は :ref:`Common Items <section-mqttmessages-common>` を参照してください。
| Each entry of ``data_chunk`` is the measurement data for each :ref:`minimum measurement unit time <section-measureparameters-vibration>`. For the common items, see :ref:`Common Items <section-mqttmessages-common>`.

.. list-table::
    :header-rows: 1
    :widths: 1, 1, 3

    * - Name
      - Type
      - Description
    * - timestamp
      - number
      - | 計測データの取得時刻。ミリ秒単位の UNIX 時刻 (UTC)
        | Time at which this data entry was acquired. UNIX time in milliseconds (UTC)
    * - Lv
      - number
      - | 計測データ取得時の振動レベル (瞬時値) [dB]
        | Vibration level (instantaneous value) at the time this data entry was acquired [dB]

.. _section-mqttmessages-weather:

Weather messages
================

| 簡易気象計のメッセージ
| Messages from weather stations

| 気象のメッセージは ``data_sum`` だけを持ちます。``data_sum`` は、最小集計単位時間内の 4 個の計測データ (16 秒ごと) から端末が計算した値です。
| Weather messages have only ``data_sum``. ``data_sum`` holds the values the terminal calculated from the 4 measurement data (every 16 seconds) within the minimum aggregate unit time.

.. _section-mqttmessages-weather1:

weather1/sum
------------

*Target Measures*

- misol Weather Station WH24C

*Destination Topic*

questar/soshinki/weather/data_measure

*Example*

.. code-block:: json

    {
      "device_id": "skz00010",
      "session_id": "01a200c3-ed50-7d41-9b2a-3f6c1e8d0a57",
      "device_data_type": "weather1/sum",
      "data_version": "20261028",
      "data_no": 1,
      "data_key": "wh",
      "data_aux": [
        "misol Weather Station WH24C"
      ],
      "data_sum": {
        "timestamp": 1795309384980,
        "wind_speed_latest": 0.0,
        "wind_speed_average": 0.0,
        "wind_speed_l50": 0.0,
        "wind_speed_max": 0.0,
        "wind_speed_max_time": 1795309336980,
        "wind_speed_min": 0.0,
        "wind_speed_min_time": 1795309336980,
        "gust_speed_latest": 0.0,
        "gust_speed_l50": 0.0,
        "wind_direction_latest": 254,
        "wind_direction_l50": 254,
        "temperature_latest": 18.4,
        "temperature_l50": 18.4,
        "humidity_latest": 49,
        "humidity_l50": 49,
        "accumulation_rainfall_latest": 18.9,
        "accumulation_rainfall_l50": 18.9,
        "uv_latest": 0,
        "uv_l50": 0,
        "light_latest": 0,
        "light_l50": 0
      }
    }

*data_sum Items*

| 共通項目は :ref:`Common Items <section-mqttmessages-common>` を参照してください。
| For the common items, see :ref:`Common Items <section-mqttmessages-common>`.

.. list-table::
    :header-rows: 1
    :widths: 1, 1, 3

    * - Name
      - Type
      - Description
    * - timestamp
      - number
      - | 集計対象の最後の計測データの取得時刻。ミリ秒単位の UNIX 時刻 (UTC)
        | Time at which the last data entry of the aggregation was acquired. UNIX time in milliseconds (UTC)
    * - wind_speed_latest
      - number
      - | 風速の最新値 [m/s]
        | Latest wind speed [m/s]
    * - wind_speed_average
      - number
      - | 最小集計単位時間内の風速の平均値 [m/s] (0.1 単位に四捨五入)
        | Average wind speed within the minimum aggregate unit time [m/s] (rounded to 0.1)
    * - wind_speed_l50
      - number
      - | 最小集計単位時間内の風速の L50 (中央値) [m/s]
        | L50 (median) wind speed within the minimum aggregate unit time [m/s]
    * - wind_speed_max
      - number
      - | 最小集計単位時間内の風速の最大値 [m/s]
        | Maximum wind speed within the minimum aggregate unit time [m/s]
    * - wind_speed_max_time
      - number
      - | wind_speed_max の取得時刻。ミリ秒単位の UNIX 時刻 (UTC)
        | Time at which wind_speed_max was acquired. UNIX time in milliseconds (UTC)
    * - wind_speed_min
      - number
      - | 最小集計単位時間内の風速の最小値 [m/s]
        | Minimum wind speed within the minimum aggregate unit time [m/s]
    * - wind_speed_min_time
      - number
      - | wind_speed_min の取得時刻。ミリ秒単位の UNIX 時刻 (UTC)
        | Time at which wind_speed_min was acquired. UNIX time in milliseconds (UTC)
    * - gust_speed_latest
      - number
      - | 瞬間風速の最新値 [m/s]
        | Latest gust speed [m/s]
    * - gust_speed_l50
      - number
      - | 最小集計単位時間内の瞬間風速の L50 (中央値) [m/s]
        | L50 (median) gust speed within the minimum aggregate unit time [m/s]
    * - wind_direction_latest
      - number
      - | 風向の最新値 [度] (0〜359、北が 0、時計回り)
        | Latest wind direction [degrees] (0 to 359, north is 0, clockwise)
    * - wind_direction_l50
      - number
      - | 最小集計単位時間内の風向の L50 (中央値) [度]
        | L50 (median) wind direction within the minimum aggregate unit time [degrees]
    * - temperature_latest
      - number
      - | 気温の最新値 [℃]
        | Latest temperature [°C]
    * - temperature_l50
      - number
      - | 最小集計単位時間内の気温の L50 (中央値) [℃]
        | L50 (median) temperature within the minimum aggregate unit time [°C]
    * - humidity_latest
      - number
      - | 湿度の最新値 [%]
        | Latest humidity [%]
    * - humidity_l50
      - number
      - | 最小集計単位時間内の湿度の L50 (中央値) [%]
        | L50 (median) humidity within the minimum aggregate unit time [%]
    * - accumulation_rainfall_latest
      - number
      - | 積算雨量の最新値 [mm]
        | Latest accumulated rainfall [mm]
    * - accumulation_rainfall_l50
      - number
      - | 最小集計単位時間内の積算雨量の L50 (中央値) [mm]
        | L50 (median) accumulated rainfall within the minimum aggregate unit time [mm]
    * - uv_latest
      - number
      - | 紫外線量の最新値 [μW/cm²]
        | Latest UV [μW/cm²]
    * - uv_l50
      - number
      - | 最小集計単位時間内の紫外線量の L50 (中央値) [μW/cm²]
        | L50 (median) UV within the minimum aggregate unit time [μW/cm²]
    * - light_latest
      - number
      - | 照度の最新値 [lux]
        | Latest light illuminance [lux]
    * - light_l50
      - number
      - | 最小集計単位時間内の照度の L50 (中央値) [lux]
        | L50 (median) light illuminance within the minimum aggregate unit time [lux]

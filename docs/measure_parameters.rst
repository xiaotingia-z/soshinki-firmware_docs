.. _chapter-measureparameters:

=======================
Parameters for measures
=======================

| 計器ごとの最小計測単位時間と最小集計単位時間を以下に示します。soshinki-firmware は最小計測単位時間ごとに計測データを取得し、最小集計単位時間ごとに 1 つの MQTT メッセージを送信します。
| The minimum measurement unit time and the minimum aggregate unit time of each measure are shown below. soshinki-firmware acquires measurement data every minimum measurement unit time, and sends one MQTT message every minimum aggregate unit time.

| 騒音計・振動計では ``data_chunk`` に「最小集計単位時間あたりの計測データ数」個のエントリが入ります。気象計では同じ数の計測データから ``data_sum`` を計算します。
| For noise and vibration measures, ``data_chunk`` contains as many entries as "Number of Measurement Data per Minimum Aggregate Unit Time". For weather measures, ``data_sum`` is calculated from the same number of measurement data.


.. _section-measureparameters-noise:

騒音計 [Noise measures]
=======================

.. list-table::
    :header-rows: 1
    :widths: 1, 1, 1, 1, 1

    * - Vendor
      - Model
      - 最小計測単位時間
        
        Minimum Measurement Unit Time
      - 最小集計単位時間
        
        Minimum Aggregate Unit Time
      - 最小集計単位時間あたりの計測データ数
        
        Number of Measurement Data per Minimum Aggregate Unit Time
    * - リオン [RION]
      - NL-42A (NL-52A)
      - 1 秒 [seconds]
      - 10 秒 [seconds]
      - 10
    * - リオン [RION]
      - NL-43 (NL-53)
      - 1 秒 [seconds]
      - 10 秒 [seconds]
      - 10
    * - アコー [ACO]
      - TYPE3666 内蔵騒音計
        
        Noise measure built-in unit
      - 0.97〜1.05 秒 [seconds]
      - 11.64〜12.60 秒 [seconds]
      - 12

.. _section-measureparameters-vibration:

振動計 [Vibration measures]
=============================

.. list-table::
    :header-rows: 1
    :widths: 1, 1, 1, 1, 1

    * - Vendor
      - Model
      - 最小計測単位時間
        
        Minimum Measurement Unit Time
      - 最小集計単位時間
        
        Minimum Aggregate Unit Time
      - 最小集計単位時間あたりの計測データ数
        
        Number of Measurement Data per Minimum Aggregate Unit Time
    * - リオン [RION]
      - VM-55
      - 1 秒 [seconds]
      - 10 秒 [seconds]
      - 10
    * - リオン [RION]
      - VM-57
      - 1 秒 [seconds]
      - 10 秒 [seconds]
      - 10
    * - アコー [ACO]
      - TYPE3666 内蔵振動計
        
        Vibration measure built-in unit
      - 0.94〜1.02 秒 [seconds]
      - 11.28〜12.24 秒 [seconds]
      - 12

.. _section-measureparameters-weather:

気象計 [Weather measures]
=========================

.. list-table::
    :header-rows: 1
    :widths: 1, 1, 1, 1, 1

    * - Vendor
      - Model
      - 最小計測単位時間
        
        Minimum Measurement Unit Time
      - 最小集計単位時間
        
        Minimum Aggregate Unit Time
      - 最小集計単位時間あたりの計測データ数
        
        Number of Measurement Data per Minimum Aggregate Unit Time
    * - misol
      - Weather Station WH24C
      - 16 秒 [seconds]
      - 64 秒 [seconds]
      - 4

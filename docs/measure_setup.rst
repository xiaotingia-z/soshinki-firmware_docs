.. _chapter-measuresetup:

=====================
Setup measure devices
=====================

.. _section-measuresetup-settings:

Settings for measure devices
============================

| 計器のシリアル通信設定を下表のとおりにしてください。soshinki-firmware に与えるボーレートは、計器側の設定と一致させる必要があります。
| Set the serial communication settings of each measure as in the table below. The baud rate given to soshinki-firmware must match the setting of the measure.

.. list-table::
    :header-rows: 1
    :widths: 1, 1, 1, 1, 1, 1

    * - Vendor
      - Model
      - Category
      - Connection Type
      - Serial Settings
      - Measure Flag
    * - リオン [RION]
      - NL-42A (NL-52A)
      - Noise
      - RS-232C
      - 19200bps 8-N-1
      - (none)
    * - リオン [RION]
      - NL-43 (NL-53)
      - Noise
      - USB
      - 19200bps 8-N-1
      - (none)
    * - リオン [RION]
      - VM-55
      - Vibration
      - RS-232C
      - 19200bps 8-N-1
      - (none)
    * - リオン [RION]
      - VM-57
      - Vibration
      - USB
      - 19200bps 8-N-1
      - (none)
    * - アコー [ACO]
      - TYPE3666 noise built-in unit
      - Noise
      - RS-232C
      - 9600bps 8-N-1 (Fixed)
      - (none)
    * - アコー [ACO]
      - TYPE3666 vibration built-in unit
      - Vibration
      - RS-232C
      - 9600bps 8-N-1 (Fixed)
      - (none)
    * - misol
      - Weather Station WH24C
      - Weather
      - USB (RS-485)
      - 9600bps 8-N-1 (Fixed)
      - ``w1``

.. _section-measuresetup-detection:

Detection of measure devices
============================

| soshinki-firmware は、起動時に各シリアルポートへ問い合わせコマンドを送り、その応答から計器のメーカー・モデルを自動判別します。判別には 1 分程度かかることがあります。
| At startup, soshinki-firmware sends inquiry commands to each serial port and automatically detects the vendor and model of the measure from the response. The detection may take about a minute.

| misol Weather Station WH24C は問い合わせコマンドに応答せず、16 秒ごとにデータを送り続けるだけなので、自動判別できません。このため、WH24C を接続したシリアルポートには計器フラグ ``w1`` を指定する必要があります。計器フラグの指定方法は :ref:`Configuration <chapter-configuration>` を参照してください。
| misol Weather Station WH24C does not respond to inquiry commands and only keeps sending data every 16 seconds, so it cannot be detected automatically. Therefore, you need to give the measure flag ``w1`` to the serial port that WH24C is connected to. For how to give the measure flags, see :ref:`Configuration <chapter-configuration>`.

| 計器フラグを指定しないシリアルポートは自動判別の対象になります。未定義の計器フラグを指定したシリアルポートは、エラーログを出力して使用されません (他のシリアルポートは動作を続けます)。
| Serial ports without a measure flag are subject to automatic detection. A serial port with an undefined measure flag is not used, with an error log (the other serial ports keep working).

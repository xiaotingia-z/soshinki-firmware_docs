.. _chapter-platforms:

================
Target Platforms
================

.. _section-platforms-terminal:

Target terminal
===============

| soshinki-firmware のターゲット端末は以下のとおりです。端末は建設現場などの遠隔地に設置され、24 時間稼働します。
| The target terminal of soshinki-firmware is as follows. Terminals are installed at remote places such as construction sites and run 24 hours a day.

.. list-table::
    :header-rows: 1
    :widths: 1, 3

    * - Item
      - Specification
    * - Hardware
      - Raspberry Pi 4 Model B
    * - OS
      - Raspberry Pi OS Lite (Bookworm, 32-bit armhf)
    * - Executable
      - ARMv7 (``armv7-unknown-linux-gnueabihf``)
    * - Serial ports
      - | UART 拡張基板 (``/dev/ttyAMA2``, ``/dev/ttyAMA3``) と USB-シリアル・アダプタ (``/dev/ttyUSB0``)
        | UART expansion board (``/dev/ttyAMA2``, ``/dev/ttyAMA3``) and USB-serial adapter (``/dev/ttyUSB0``)
    * - Real-time clock
      - DS3231 (I2C)
    * - Local database
      - Redis

| 標準構成では、騒音計と振動計を ``/dev/ttyAMA2`` と ``/dev/ttyAMA3`` に (計器種別は自動判別されるので順不同)、簡易気象計を ``/dev/ttyUSB0`` に接続します (``.env/.env.release.raspi`` の ``SERIAL_*`` を参照)。
| In the standard configuration, the noise meter and the vibration meter are connected to ``/dev/ttyAMA2`` and ``/dev/ttyAMA3`` (in any order, as the measure types are detected automatically), and the weather station to ``/dev/ttyUSB0`` (see ``SERIAL_*`` in ``.env/.env.release.raspi``).

.. _section-platforms-development:

Development platforms
=====================

| 開発・試験には以下のプラットホームを使用できます。
| The following platforms can be used for development and testing.

.. list-table::
    :header-rows: 1
    :widths: 1, 3

    * - Platform
      - Reference
    * - Windows WSL2 Ubuntu 24.04
      - :ref:`Running on WSL <chapter-wsllinux>`
    * - Ubuntu 24.04 (native)
      - :ref:`Installation <section-prerequisites-linux>`
    * - macOS (Apple silicon)
      - :ref:`Installation <section-prerequisites-macos>`

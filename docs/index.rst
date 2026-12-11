.. soshinki-firmware documentation master file.

=================================
soshinki-firmware documentation
=================================

| 本ドキュメントは、騒音・振動・気象計測システム (Soshinki) の端末ファームウェア `soshinki-firmware <https://github.com/questar-ac/soshinki-firmware>`_ のドキュメントです。
| This is the documentation of `soshinki-firmware <https://github.com/questar-ac/soshinki-firmware>`_, the terminal firmware of the noise, vibration and weather measurement system (Soshinki).

| フロントエンドを開発する方は、まず :ref:`Overview <chapter-overview>` と :ref:`MQTT Messages <chapter-mqttmessages>` をお読みください。
| If you develop a frontend, start with :ref:`Overview <chapter-overview>` and :ref:`MQTT Messages <chapter-mqttmessages>`.

Contents
--------

.. toctree::
    :maxdepth: 2
    :caption: Getting started

    ./overview
    ./installation
    ./wsl_linux
    ./usbserial_setup
    ./measure_setup
    ./configuration
    ./raspberrypi

.. toctree::
    :maxdepth: 2
    :caption: Interface and data

    ./interface
    ./common_definition
    ./mqtt_messages

.. toctree::
    :maxdepth: 2
    :caption: Target hardware

    ./platforms
    ./measure_parameters

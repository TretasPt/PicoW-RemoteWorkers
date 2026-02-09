# PicoW-RemoteWorkers

MicroPython application to serve as a base for usecases where setting up and managing worker applications remotely over the internet is needed.

## Project goals

This project aims to meet wo main objectives:
    - Camera timer worker application. For long exposure time-lapses.
    - Web interface for worker management.

There are also some requisites I would like for personal learning reasons:
    - 3 mode wifi connectiviy:
        - AP mode
            - The device acts as an Access Point and the user connects directly to it.
            - Attempts to esclate into LAN mode.
        - LAN mode
            - The device acts as a normal wifi node. The user connects to the usual wifi.
            - The user can use normal wifi and still access the web interface.
            - Access only inside the local network.
            - Attempts to escalate into WAN mode.
        - WAN mode
            - The device acts as a normal wifi node. The user connects to the usual wifi.
            - The user can use normal wifi and still access the web interface.
            - Access not limited to the internal network.
            - Automatically handles port forwarding with UPnP for internet access.
    - JSON based camera configuration.

## Predecessors

I had one attempt at making a [Camera timer](https://github.com/TretasPt/PICO-CameraTimer) some time ago. Part of the code may be used as inspiration.
A copy will be in /ARCHIVE/CameraWorker

I also had an attempt at making a [Pico W IO WEB management](https://github.com/TretasPt/Pico2W-IO-Site) project some time ago. Part of the code may also be used as a reference.
A copy will be in /ARCHIVE/WEB

Lastly, I used generative AI to make some quick prototypes of how this project could look like. Some of the project structuring decisions may be used as an inspiration from here.
A copy will be in /ARCHIVE/AIPrototype\

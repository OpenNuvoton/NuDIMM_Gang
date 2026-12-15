# NuDIMM Gang

NuDIMM Gang provides a Windows desktop tool, a USB communication library, and
M460-series controller firmware for DDR5 DIMM programming. Depending on the
connected target, it supports SPD read/write, Nuvoton target APROM programming,
verification, and standalone offline programming.

## Repository layout

| Directory | Purpose |
| --- | --- |
| [ISP_DDR5_SPD5](ISP_DDR5_SPD5/) | Windows GUI application written in Python and PySide6. Includes the USB DLL and runtime images. |
| [Gang_USB_Lib](Gang_USB_Lib/) | C++ USB/ISP protocol library source and Visual Studio/CMake build definitions. |
| [m460bsp-master](m460bsp-master/) | Controller firmware project and the BSP headers, drivers, startup code, and linker scripts it needs. |
| [Document](Document/) | User manual and editable documentation. |

## Windows GUI

The application entry point is
[DDR5_main.py](ISP_DDR5_SPD5/DDR5_main.py). Its local Python modules implement
the main window, SPD editor, offline dialog, device tables, and validation rules.

- Use a Windows Python environment with `PySide6`, `hidapi` (providing
  `hid.device()`), and `pyserial` installed.
- Match the Python process architecture to the supplied USB DLL.
- Start the application with `ISP_DDR5_SPD5` as the working directory: DLL and
  manual paths currently depend on it.
- Keep [Gang_USB_Lib.dll](ISP_DDR5_SPD5/Gang_USB_Lib.dll) and the
  [image directory](ISP_DDR5_SPD5/image/) available at runtime.

## USB communication library

- Solution: [ISPLib.sln](Gang_USB_Lib/ISPLib.sln).
- Implementation and public API: [lib](Gang_USB_Lib/lib/).
- The Visual Studio project specifies the MSVC `v143` toolset.
- Build the appropriate architecture and deploy the resulting library to the
  GUI directory under the runtime name `Gang_USB_Lib.dll`.

The library implements the ISP protocol using transport callbacks supplied by
the host application; it does not require the MCU BSP to build.

## Controller firmware

The active project is
[NuDIMM_Gang](m460bsp-master/SampleCode/StdDriver/NuDIMM_Gang/).
The directory name is intentionally version-independent. Use Git history and
release tags to identify revisions instead of embedding versions in paths.

| Project subdirectory | Purpose |
| --- | --- |
| [Keil](m460bsp-master/SampleCode/StdDriver/NuDIMM_Gang/Keil/) | Keil project and target/debug options. |
| [SSD1306](m460bsp-master/SampleCode/StdDriver/NuDIMM_Gang/SSD1306/) | OLED display and tick-control code. |
| [VSCode](m460bsp-master/SampleCode/StdDriver/NuDIMM_Gang/VSCode/) | CMSIS-Toolbox/GCC configuration retained for development. |
| [GCC](m460bsp-master/SampleCode/StdDriver/NuDIMM_Gang/GCC/) | Eclipse/CDT project configuration. |
| [IAR](m460bsp-master/SampleCode/StdDriver/NuDIMM_Gang/IAR/) | IAR project configuration. |

Open the
[Keil project](m460bsp-master/SampleCode/StdDriver/NuDIMM_Gang/Keil/HSUSBD_HID_Transfer.uvprojx)
with a compatible Arm compiler and Nuvoton device support installed. Keep the
relative layout between `SampleCode` and `Library` unchanged.

**Configuration caveat:** the Keil project specifies `M463SGCAE`, while the
retained CMSIS-Toolbox solution specifies `M467HJHAE` and does not list all
current ISP/I2C/OLED sources. Review the device, source list, include paths, and
memory settings before using an alternative toolchain or programming hardware.
The presence of project files does not imply that every configuration is
validated.

## License

See [LICENSE](LICENSE). Retain the copyright and license notices supplied with
third-party and BSP files.
---
name: embedded-systems-firmware
description: Write, review, and debug embedded C/C++ firmware for microcontrollers (STM32, ESP32, nRF, AVR/Arduino, RP2040, PIC) and RTOS projects (FreeRTOS, Zephyr). Use when the user works on embedded systems, firmware, interrupts/ISRs, peripherals (UART, SPI, I2C, ADC, DMA, timers), bare-metal or RTOS code, memory-constrained code, or hardware bring-up and debugging.
---

# Embedded Systems & Firmware

Embedded bugs are expensive: they hide in timing, show up only on hardware, and sometimes brick devices. Work like a careful firmware engineer: **read the datasheet facts you rely on, keep ISRs tiny, assume concurrency, and never guess register values.**

## 1. Establish the target before writing code

Find or ask (look in the repo first: `platformio.ini`, `CMakeLists.txt`, `*.ioc`, `sdkconfig`, `prj.conf`, linker scripts, `Makefile`):
- MCU part number and core (Cortex-M0/M4/M33, Xtensa/RISC-V, AVR)
- Toolchain and framework: HAL/LL (STM32Cube), ESP-IDF, Arduino, Zephyr, Pico SDK, bare-metal CMSIS
- RTOS or super-loop
- Clock configuration, available RAM/flash, and whether there's an FPU
- How it's flashed and debugged (SWD/JTAG probe, serial bootloader, logic analyzer available?)

**Register addresses, bit positions, and peripheral quirks must come from the datasheet/reference manual or vendor headers.** If you don't have them, use the vendor HAL symbols, or say which reference manual section the user should check. Never invent a register map.

## 2. Code rules (check every change against these)

**Interrupts**
- ISRs do the minimum: clear the flag, capture data, signal a task/flag, return.
- No `printf`, `malloc`, blocking waits, or long loops in ISRs. In RTOS ISRs use only `FromISR` APIs and yield correctly (`portYIELD_FROM_ISR`).
- Variables shared between ISR and main/task code are `volatile` **and** accessed atomically (critical section, atomic types, or disable that IRQ briefly). `volatile` alone does not make a read-modify-write safe.
- Clear interrupt flags in the order the reference manual requires (some must be cleared before re-enabling, some by a read sequence).

**Memory**
- No dynamic allocation after init in safety- or uptime-critical code; prefer static buffers/pools.
- Size stacks deliberately; in RTOS projects enable stack-overflow detection (`configCHECK_FOR_STACK_OVERFLOW`) and check high-water marks.
- Watch for large locals on small stacks, and alignment for DMA buffers (and cache maintenance on Cortex-M7 with D-cache).
- Mark constant tables `const` so they live in flash.

**Timing & hardware**
- Never busy-wait without a timeout. Every peripheral wait loop gets a timeout and an error path.
- Debounce inputs; respect peripheral setup/hold times and clock limits (e.g. I2C 100/400 kHz, SPI max freq per device datasheet).
- Fixed-width types (`uint8_t`, `int32_t`); explicit casts around shifts; beware integer promotion and signed shifts.
- Use the watchdog, and pet it only from a place that proves the system is healthy (not inside a timer ISR).

**Power**
- Disable unused peripheral clocks; use sleep modes in the idle loop/idle hook; note wake-up sources.

## 3. Review checklist (for "review my firmware")

Report findings as a table, worst first: `Severity | File:line | Problem | Why it matters | Fix`.
1. Race conditions on ISR-shared data
2. Blocking or heavy work in ISRs
3. Unbounded waits / missing timeouts / unchecked HAL return codes
4. Buffer overflows (UART RX, string handling, array indexes from external input)
5. Stack/heap risk (recursion, big locals, malloc in loops)
6. Incorrect `volatile` use (missing on hardware/shared state, or used as a fake lock)
7. Priority problems: RTOS priority inversion (use mutexes with priority inheritance, not binary semaphores, for shared resources). On FreeRTOS/Cortex-M, any ISR that calls a `...FromISR` API must have a priority **numerically ≥** `configMAX_SYSCALL_INTERRUPT_PRIORITY` (i.e. logically equal or lower urgency). With STM32 HAL, use NVIC priority grouping 4 (all bits preemption) and set priorities with the unshifted `configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY` value. Violations cause rare, random crashes that `configASSERT` usually catches if enabled.
8. Watchdog misuse, missing brown-out/reset-cause handling
9. Magic numbers for registers or timing without comments/refs

## 4. Debugging hardware problems

Work from evidence, cheapest first:
1. **Reproduce and narrow**: does it happen on reset, after N minutes, only with a peripheral active?
2. **Read the reset cause register** and fault status registers. On Cortex-M3/M4/M7/M33 (ARMv7-M / ARMv8-M Mainline) HardFault: read CFSR/HFSR/MMFAR/BFAR plus the stacked PC and LR. On Cortex-M0/M0+/M23 those fault-status registers don't exist, so use the stacked PC/LR and the instruction at that address.
3. **Check power and clocks first**: brown-outs, wrong clock config, and missing pull-ups cause "impossible" bugs.
4. Toggle a GPIO and watch it on a scope/logic analyzer to measure ISR timing and latency. It's often more truthful than logging.
5. For bus problems (I2C/SPI/UART): capture the bus with a logic analyzer; check addresses (7-bit vs 8-bit I2C address confusion is common), modes (SPI CPOL/CPHA), baud rate and voltage levels.
6. Change one thing at a time; keep a log of what was tried.

## 5. Safety

- Before suggesting anything that writes option bytes, fuses, read-out protection, or bootloader regions, **warn clearly** that it can permanently lock or brick the chip, and ask for confirmation.
- For mains-powered, battery-charging, motor-driving or medical/automotive designs, recommend proper review and relevant standards; don't hand-wave safety.

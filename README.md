# NeHe Atari 2600 Smart Disassembler

**Runs on Windows, Linux and macOS.** The release download is for Windows; on Linux and macOS, build from source with `build_linux.sh` or `build_mac.sh`. macOS is untested.

## Easy setup (from the source code)

Download the source (**Code**, then **Download ZIP**) and unzip it. Then:

- **Windows:** double-click `setup.bat`.
- **Linux and macOS:** run `sh setup.sh`.

A small window offers **Open in a terminal**, **Build single program**, **Add shortcuts** and **Install / repair**. It installs what is needed, and asks before installing Python or other tools.

My attempt at an advanced, intelligent disassembler for Atari 2600 ROMs. Uses code flow analysis, CPU simulation, and pattern recognition to produce clean, reassemblable 6502 assembly output.

**Created by Jeff Molofee (NeHe) — 2026**

---

<p align="center"><img src="app_image.jpg" width="500" alt="Example disassembler output"></p>

---

## What's New

### v2.0.1

- **Fixed:** running it without a ROM file now shows the help instead of crashing.

### v2.0.0

- **Added:** build scripts for Linux (`build_linux.sh`) and macOS (`build_mac.sh`). Windows is tested most; macOS is untested. The download is for Windows.
- The Windows build script is now `build_windows.bat` (was `build.bat`).
- No changes to the program itself on Windows.

## A Personal Note

This was a fun side project — something I'd always wanted to try building from scratch. Writing your own disassembler is a surprisingly deep rabbit hole, and a great way to really understand what's happening inside a classic ROM.

If you need a production-ready 6502 disassembler, there are excellent tools that will serve you far better for serious work — [Ghidra](https://ghidra-sre.org/) (with its 6502 processor module) is the gold standard for reverse engineering, [IDA Pro](https://hex-rays.com/ida-pro/) is another industry staple, and for Atari 2600 specifically, [Distella](https://github.com/gdb/distella) has been the go-to disassembler for decades.

The real motivation was simple: I wanted to take a classic ROM like *Frogs and Flies*, crack it open, understand how it worked, and eventually re-create it using my own tools. So I built this disassembler to get clean, readable output, and a companion [NeHe Atari 2600 Assembler](https://github.com/nehe) to put it back together. The whole point was the round-trip — disassemble, study, tweak, reassemble — just for the fun of it.

It's nowhere near as capable as the tools listed above, but for exploring Atari 2600 ROMs and feeding output into the companion assembler, it does exactly what I needed.

## Features

### 🎯 Intelligent Code Analysis
- **Code Flow Analysis** — Recursive descent from the RESET vector to trace all reachable code
- **CPU Simulation** — Exhaustive static execution tracing for near-100% code coverage
- **Code/Data Separation** — Automatically distinguishes instructions from binary data
- **Variable Tracking** — Identifies and names zero-page RAM variables
- **Pattern Recognition** — Detects VBLANK routines, sprite kernels, timer sequences, and more
- **Cross-References** — Tracks subroutine call relationships

### 🏦 Bank Switching Support
- **F8 (8K)** — 2 × 4K banks
- **F6 (16K)** — 4 × 4K banks
- **F4 (32K)** — 8 × 4K banks
- **FA (12K)** — 3 × 4K banks (CBS)
- **FE (8K)** — 2 × 4K banks (Activision)
- **3F** — Variable size (Tigervision)
- Automatic hotspot detection and bank mapping

### 📚 Complete 6502/6507 Opcode Support
- All legal 6502 opcodes
- Full illegal/undocumented opcode support
- Processor flag annotations (N, V, Z, C)
- Operation descriptions (e.g., `A = M`, `A = A + M + C`)
- Accurate CPU cycle counts per instruction

### 🎨 High-Quality Output
- **Reassemblable** — Output is designed to be fed directly into the NeHe Atari 2600 Assembler
- **Symbol Resolution** — Uses standard Atari 2600 hardware register names (WSYNC, GRP0, etc.)
- **Smart Comments** — Context-aware comments for TIA/RIOT register accesses
- **Data Visualization** — ASCII art representation of sprite graphics data
- **TIA Data Labeling** — Automatically labels ROM data blocks by hardware usage (graphics, audio, etc.)

## Quick Start

### Standalone Executable

Download the prebuilt Windows executable from the [Releases](../../releases) page (no Python required):

```
NeHe-Atari2600-Disassembler.exe rom\game.a26
```

### Using Python

```bash
python disassembler.py rom/game.a26
```

### With Options

```bash
# Add comments and cycle counts
python disassembler.py rom/game.a26 --comments --cycles

# Full-featured output
python disassembler.py rom/game.a26 --comments --cycles --show-flags --show-operations --xrefs

# Save to file
python disassembler.py rom/game.a26 -o output.asm
```

## Command-Line Options

| Flag | Description |
|------|-------------|
| `-o <file>` | Write output to file (default: stdout) |
| `--comments` | Enable context-aware instruction comments |
| `--cycles` | Show CPU cycle counts per instruction |
| `--show-flags` | Show processor flags affected (N, V, Z, C) |
| `--show-operations` | Show operation descriptions (e.g., `A = M`) |
| `--xrefs` | Show cross-references between subroutines |
| `--visualize-data` | Render graphics data as ASCII art |
| `--addresses` | Prefix each instruction with its memory address |
| `--hex` | Show raw hex bytes for each instruction |
| `--disable-labels` | Disable automatic label generation |

## Example Output

```asm
; ============================================================================
; SUBROUTINE - 15 bytes
; Called from: 2 locations
; ============================================================================

Subroutine_F00C:
  CMP    #$00             ; Compare accumulator
  BNE    Branch_F014      ; Branch if not equal (not zero)
  LDA    #$01             ; Load accumulator
  STA    <WSYNC           ; Wait for horizontal blank
  RTS                     ; Return from subroutine
```

With `--cycles --show-flags --show-operations`:

```asm
  CMP    #$00      ; [     2] | Flags: N Z C | A - M          | Compare accumulator
  BNE    Branch    ; [ 2+t+p] |              | Branch if Z = 0 | Branch if not equal
  LDA    #$01      ; [     2] | Flags: N Z   | A = M          | Load accumulator
  STA    <WSYNC    ; [     3] |              | M = A          | Wait for horizontal blank
  RTS              ; [     6] |              | Pull PC, PC+1  | Return from subroutine
```

## Project Structure

```
NeHe - Atari 2600 Disassembler/
├── disassembler.py          # Main entry point — code flow analysis and output generation
├── core_opcodes.py          # Complete 6502/6507 opcode table, flags, cycle counts
├── symbols_and_tracking.py  # Hardware register symbols, variable tracker, cross-referencer
├── analyzers.py             # Pattern recognition, code section analysis, data comments
├── banking.py               # Bank switching detection and address mapping
├── cpu_simulator.py         # Static CPU execution tracer for deep code coverage
├── README.md                # This file
└── rom/                     # Place your .a26 ROM files here (not included)
```

## How It Works

### Step 1 — Bank Switching Detection

The disassembler first determines the ROM size and detects the bank switching scheme by scanning for hotspot address accesses in the binary.

### Step 2 — Code Flow Analysis (Static Pass)

Starting from the RESET vector (`$FFFC–$FFFD`), the disassembler performs recursive descent:
- Follows `JSR`/`JMP` targets
- Traces both sides of branch instructions
- Stops at `RTS`/`RTI`/unconditional `JMP`

### Step 3 — CPU Simulation (Deep Pass)

After the static pass, a static CPU execution simulator seeds every ROM byte as a potential entry point and traces all reachable code paths. This produces near-100% code coverage and catches code unreachable from the RESET vector alone.

### Step 4 — Variable & Pattern Analysis

- Zero-page RAM accesses are tracked and named (e.g., `Var_80`, pointer pairs)
- Common Atari 2600 patterns are identified (VBLANK timing, sprite kernels, etc.)
- TIA register write chains are traced backward to label ROM data blocks

### Step 5 — Label Generation

Labels are created only for real jump/call/branch targets:
- `Subroutine_XXXX` — JSR targets that end with RTS/RTI
- `Jump_XXXX` — JMP targets
- `Branch_XXXX` — conditional branch targets
- `GraphicsData_XXXX`, `AudioData_XXXX`, etc. — ROM data blocks identified by TIA usage

### Step 6 — Assembly Output

The final pass writes the assembly file with:
- Correct `ORG` directives for each bank
- All code as instructions with optional comments
- All data regions as `.byte` sequences
- Symbol definitions for zero-page variables and hardware registers

## ROM Placement

Place your `.a26` ROM files in the `rom/` folder:

```
rom/
├── game.a26
└── another_game.a26
```

Then run:

```bash
python disassembler.py rom/game.a26 -o rom/game.asm
```

> **Note:** ROM files are not included. Only supply ROMs you legally own.

## Building from source

Run **`build_windows.bat`** (double-click it, or run it from a command prompt in this folder). It needs Python 3.11 or newer on the PATH; it sets up a local `.venv`, installs the requirements and PyInstaller, and builds `dist\NeHe-Atari2600-Disassembler.exe`.

Releases are made the same way: the GitHub **Release** workflow (`.github/workflows/release.yml`, run from the Actions tab with a version such as `v1.2.3`) runs `build_windows.bat`, then publishes `NeHe-Atari2600-Disassembler-vX.Y.Z-windows-x64.zip` holding the program, `README.md`, `LICENSE` and `app_image.jpg`.

## Requirements

- Python 3.8 or higher
- No external dependencies

## References

- [6502.org Opcode Tutorial](http://www.6502.org/tutorials/6502opcodes.html)
- [Masswerk 6502 Instruction Set](https://www.masswerk.at/6502/6502_instruction_set.html)
- [Atari 2600 Advanced Programming Guide](https://www.atarihq.com/danb/files/2600_Advanced_Programming_Guide.txt)
- [Stella Programmer's Guide](https://alienbill.com/2600/101/docs/stella.html)

## Building on Linux and macOS

```bash
sh build_linux.sh   # Linux
sh build_mac.sh     # macOS
```

On Ubuntu, Debian and Mint the Linux scripts install the system packages they need (`sudo` asks for your password).

Needs Python 3.11+ with venv (Debian/Ubuntu: `sudo apt install python3-venv`). The program is written to `dist/`. Windows, Linux and macOS build files are included, but only Windows has been tested thoroughly. The release download is for Windows. On a Mac, get Python from Homebrew (`brew install python@3.12`).

## License

Licensed under the **GNU General Public License v3.0** (GPL-3.0). Free to use and change; if you share a modified version, you must share its source under the same license. See [LICENSE](LICENSE).

© 2026 Jeff Molofee

## Support

If you find this project useful, you can support my work on [Ko-fi](https://ko-fi.com/nehegl).

[![Support me on Ko-fi](https://ko-fi.com/img/githubbutton_sm.svg)](https://ko-fi.com/nehegl)

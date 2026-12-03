# System Profile

**Student:** Jatin Sharma
**Roll No:** 2601060093
**Programme:** BCA (AI & Data Science), Section C
**University:** K.R. Mangalam University, Gurugram
**Captured on:** 3 December 2026, 10:13 IST
**Workstation hostname:** `bazzite`

All values below were read directly from the Linux terminal on this workstation using
`lscpu`, `free -h`, `lsblk`, `/sys/block/nvme0n1/queue/rotational`, `uname -a` and
`/etc/os-release`. No values were copied from a shopping page or invented.

## Hardware and Operating System Specification

| Component | Specification |
|---|---|
| CPU model | 13th Gen Intel(R) Core(TM) i5-13450HX (GenuineIntel, x86_64) |
| CPU cores / threads | 10 physical cores, 16 logical processors (2 threads per core, 1 socket) |
| CPU clock (reported) | 800 MHz – 2400 MHz (scaling governor active) |
| Total RAM | 15 GiB |
| Available RAM | 8.8 GiB available at capture time (`free -h`) |
| Swap | 7.7 GiB zram swap (`zram0`) |
| Primary storage | 953.9 GB NVMe SSD — Samsung `MZAL81T0HFLB-00BL2` |
| Storage type | SSD (`ROTA = 0`, confirmed from `/sys/block/nvme0n1/queue/rotational`) |
| Primary Linux partition | 148 GB (`nvme0n1p6`) mounted at `/var` and `/var/home`; 40 GB used, 107 GB free |
| Windows partition (dual boot) | 801.5 GB (`nvme0n1p3`) mounted at `/run/media/Jatin_Sharma/Windows-SSD`; 103 GB used, 699 GB free |
| Operating system | Bazzite 45.20261117.1 (Kinoite), Fedora 45 base, ID `bazzite` |
| Kernel version | `7.3.4-ogc8.1.fc45.x86_64` |
| Architecture | x86_64 (64-bit) |

### Commands used

```bash
lscpu
free -h
lsblk -o NAME,SIZE,ROTA,TYPE,MODEL,MOUNTPOINTS
cat /sys/block/nvme0n1/queue/rotational
uname -a
cat /etc/os-release
```

### Evidence: CPU (`lscpu`)

```text
Architecture:            x86_64
CPU(s):                  16
Vendor ID:               GenuineIntel
Model name:              13th Gen Intel(R) Core(TM) i5-13450HX
CPU family:              6
Model:                   183
Thread(s) per core:      2
Core(s) per socket:      10
Socket(s):               1
L2 cache:                9.5 MiB
L3 cache:                20 MiB
Virtualization:          VT-x
```

### Evidence: Memory (`free -h`)

```text
               total        used        free      shared  buff/cache   available
Mem:            15Gi       6.5Gi       186Mi       1.0Gi       9.9Gi       8.8Gi
Swap:          7.7Gi          0B       7.7Gi
```

### Evidence: Storage (`lsblk`)

```text
NAME          SIZE ROTA TYPE MODEL                      MOUNTPOINTS
zram0         7.7G    0 disk                            [SWAP]
nvme0n1     953.9G    0 disk SAMSUNG MZAL81T0HFLB-00BL2
├─nvme0n1p1   450M    0 part                            /boot/efi
├─nvme0n1p2    16M    0 part
├─nvme0n1p3 801.5G    0 part                            /run/media/Jatin_Sharma/Windows-SSD
├─nvme0n1p4     2G    0 part
├─nvme0n1p5     2G    0 part                            /boot
└─nvme0n1p6   148G    0 part                            /var/home
```

`ROTA = 0` means the kernel does **not** treat the device as a rotating disk, so the
primary storage is a solid-state drive (NVMe), not a hard disk drive.

### Evidence: Operating system and kernel (`uname -a`)

```text
Linux bazzite 7.3.4-ogc8.1.fc45.x86_64 #1 SMP PREEMPT_DYNAMIC Tue Nov 17 02:45:33 UTC 2026 x86_64 GNU/Linux
```

```text
NAME="Bazzite"
VERSION="45.20261117.1 (Kinoite)"
RELEASE_TYPE=stable
ID=bazzite
ID_LIKE="fedora"
VERSION_ID=45
VERSION_CODENAME="Kinoite"
PRETTY_NAME="Bazzite"
```

---

## Binary Number Representation

### 1. Decimal 75 converted to binary (repeated division by 2)

| Division | Quotient | Remainder |
|---|---|---|
| 75 ÷ 2 | 37 | **1** |
| 37 ÷ 2 | 18 | **1** |
| 18 ÷ 2 | 9 | **0** |
| 9 ÷ 2 | 4 | **1** |
| 4 ÷ 2 | 2 | **0** |
| 2 ÷ 2 | 1 | **0** |
| 1 ÷ 2 | 0 | **1** |

The remainders are read from the **bottom to the top** (last remainder first):

```text
75 (decimal) = 1001011 (binary)
```

Verification by positional weights:

```text
1×64 + 0×32 + 0×16 + 1×8 + 0×4 + 1×2 + 1×1
= 64 + 8 + 2 + 1
= 75
```

### 2. Binary 110101 converted back to decimal (positional weight method)

| Bit position | 5 | 4 | 3 | 2 | 1 | 0 |
|---|---|---|---|---|---|---|
| Binary digit | 1 | 1 | 0 | 1 | 0 | 1 |
| Weight (2ⁿ) | 32 | 16 | 8 | 4 | 2 | 1 |
| Product | 32 | 16 | 0 | 4 | 0 | 1 |

```text
110101₂ = 1×32 + 1×16 + 0×8 + 1×4 + 0×2 + 1×1
        = 32 + 16 + 0 + 4 + 0 + 1
        = 53₁₀
```

### 3. Why computers use binary internally

Computers use binary because their digital circuits are built from transistors that
have two reliable, easily distinguishable states — ON (1) and OFF (0) — so representing
all data with only those two voltage levels makes storage and logic operations simple,
fast and resistant to small electrical noise.

### Cross-check with Python

```bash
python3 -c "print(bin(75), int('110101', 2))"
# 0b1001011 53
```

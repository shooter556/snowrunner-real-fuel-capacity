# SnowRunner Real Fuel Capacity

[中文](#中文) | [English](#english)

---

## 中文

把 SnowRunner 所有车辆的油箱，以及油桶配件、加油车厢、油罐拖车的容量，改成尽量接近真实车辆的数值（精确到 10 L）。

### 适用版本

- Steam build **26218478**（2026-11-07 更新），包含到 `dlc_19` 的所有 DLC 车辆。
- 游戏更新后 `initial.pak` 会被覆盖，需要重新安装；如果车辆文件有变化，最好用脚本重新生成（见下文）。

### 改了什么

- **车辆油箱**：120 辆车中 84 辆增大，36 辆保持原值。
  - 取真实原型车的**最大配置**（含副油箱）。
  - 真实值小于或等于原版的，保持原版不变（不缩小油箱）。
  - 完全没有真实原型的虚构车辆，保持原版不变。
  - 有原型但查不到油箱资料、或原型无法确认的，按同级别真实车辆估算。每辆车的原型、来源和可信度见 [`data/trucks.csv`](data/trucks.csv)。
- **油罐配件 / 油罐拖车**：32 项增大，满载重量按柴油真实密度 0.84 kg/L 重算。
  - 油罐类：按游戏模型里油罐液体形状体积 ×0.85 计算。
  - 油罐半挂车：几何体积过大，封顶为真实常见尺寸（普通 38,000 L，重型 45,000 L）。
  - 维修/加油服务车厢：按真实服务车估算（普通 3,800 L，大型 7,600 L）。
  - 车顶架、后备箱上的油桶本来就是每桶约 20 L，与真实一致，保持不变。
  - 详见 [`data/addons.csv`](data/addons.csv)。
- 油耗没有改。

### 安装（手动）

1. 进入游戏目录 `SnowRunner\preload\paks\client\`，**先备份 `initial.pak`**。
2. 用 WinRAR 打开 `initial.pak`。
3. 把本仓库 `mod` 目录里的 `[media]` 文件夹拖进 `initial.pak`，覆盖同名文件。
4. 关闭 WinRAR，启动游戏。

已有车辆的当前油量不会自动变化，加一次油即可看到新容量。多人游戏需要所有玩家都安装。

### 安装（脚本，需要 Python 3）

```sh
# 从你自己的原版 initial.pak 生成 mod 文件（只读，不改游戏文件）
python3 tools/build.py -p "<游戏目录>/preload/paks/client/initial.pak"

# 先演练，再正式安装（会自动备份为 initial.pak.bak-realfuel）
python3 tools/install.py -p "<游戏目录>/preload/paks/client/initial.pak" -n
python3 tools/install.py -p "<游戏目录>/preload/paks/client/initial.pak" -r
```

### 从旧版本升级

新版本可能把某些车改回原版值（例如虚构车辆），对应的文件会从 `mod/` 中删除。直接覆盖安装不会还原这些文件，所以升级时要先还原原版 `initial.pak`，再重新安装：

- 手动：用备份替换 `initial.pak`，再按上面的步骤重新拖入 `[media]`。
- 脚本：先 `python3 tools/install.py -p "<...>/initial.pak" -u -r` 还原，再 `python3 tools/install.py -p "<...>/initial.pak" -r` 安装。

### 卸载

- 手动：删除 `initial.pak`，把备份改名回 `initial.pak`。
- 脚本：`python3 tools/install.py -p "<...>/initial.pak" -u -r`
- 或者在 Steam 里“验证游戏文件完整性”。

### 仓库结构

| 路径 | 内容 |
|---|---|
| `mod/[media]/` | 修改后的车辆、配件 XML（可直接拖进 `initial.pak`） |
| `mod/CHANGES.tsv` | 每个文件的修改前后数值 |
| `data/trucks.csv` | 车辆：原型、原版值、真实值、实际采用值、可信度、来源 |
| `data/addons.csv` | 配件/拖车：原版值、采用值、满载重量、依据 |
| `data/sources/` | 调研原始数据、原版数值导出、旧 mod 数据 |
| `tools/` | 生成和安装脚本 |

### 致谢与声明

- 部分原版车辆数据参考了 ElfVierzhen 的旧 mod “Fuel capacities based on real data” v1.7（`data/sources/elfvierzhen_v1.7.csv`）。
- 脚本和数据以 [MIT 协议](LICENSE) 发布；`mod/` 下的 XML 是修改过的游戏文件，版权归 Saber Interactive / Focus Entertainment 所有，不在 MIT 协议范围内。
- 本项目是非官方的爱好者 mod，使用风险自负，修改前请务必备份。

---

## English

Changes the fuel capacity of every SnowRunner truck, plus jerrycan addons, fuel/service bodies and fuel tank trailers, to values as close to the real-world vehicles as possible (rounded to 10 L).

### Game version

- Steam build **26218478** (updated 2026-11-07), covering all DLC trucks up to `dlc_19`.
- Game updates overwrite `initial.pak`, so reinstall after every update. If truck files have changed, regenerate the mod with the scripts (see below).

### What changes

- **Truck fuel tanks**: 84 of 120 trucks get bigger tanks; 36 keep the vanilla value.
  - Uses the real prototype's **largest factory configuration** (auxiliary tanks included).
  - If the real value is lower than or equal to vanilla, vanilla is kept (no tank gets smaller).
  - Fictional trucks with no real prototype keep the vanilla value.
  - Where the prototype is known but has no published tank size, or cannot be confirmed, the value is estimated from comparable real trucks. Prototype, source and confidence for every truck are in [`data/trucks.csv`](data/trucks.csv).
- **Fuel tank addons / tanker trailers**: 32 items get bigger, and their full-load mass is recalculated with real diesel density (0.84 kg/L).
  - Tank bodies: 0.85 × the volume of the fluid shape defined in the game model.
  - Fuel semitrailers: the geometry is oversized, so they are capped at common real sizes (38,000 L standard, 45,000 L heavy).
  - Service/maintenance bodies: estimated from real fuel & lube service trucks (3,800 L standard, 7,600 L large).
  - Jerrycans on roof racks and trunks are already about 20 L each, matching reality, so they are unchanged.
  - Details in [`data/addons.csv`](data/addons.csv).
- Fuel consumption is not changed.

### Install (manual)

1. Go to `SnowRunner\preload\paks\client\` in the game folder and **back up `initial.pak` first**.
2. Open `initial.pak` with WinRAR.
3. Drag the `[media]` folder from this repo's `mod` folder into `initial.pak`, overwriting existing files.
4. Close WinRAR and start the game.

The current fuel level of existing trucks does not change by itself; refuel once to see the new capacity. In multiplayer, every player needs the mod.

### Install (scripts, Python 3)

```sh
# Generate the mod files from your own vanilla initial.pak (read only)
python3 tools/build.py -p "<game dir>/preload/paks/client/initial.pak"

# Dry run first, then install for real (backs up to initial.pak.bak-realfuel)
python3 tools/install.py -p "<game dir>/preload/paks/client/initial.pak" -n
python3 tools/install.py -p "<game dir>/preload/paks/client/initial.pak" -r
```

### Upgrading from an older version

A new version may return some trucks to vanilla (e.g. fictional trucks), and their files are then removed from `mod/`. Installing over the old version does not undo those files, so restore the vanilla `initial.pak` first and then install again:

- Manual: replace `initial.pak` with your backup, then drag in `[media]` again as above.
- Scripts: `python3 tools/install.py -p "<...>/initial.pak" -u -r` to restore, then `python3 tools/install.py -p "<...>/initial.pak" -r` to install.

### Uninstall

- Manual: delete `initial.pak` and rename your backup back to `initial.pak`.
- Script: `python3 tools/install.py -p "<...>/initial.pak" -u -r`
- Or use Steam's "Verify integrity of game files".

### Repository layout

| Path | Content |
|---|---|
| `mod/[media]/` | Modified truck and addon XML files (drag into `initial.pak`) |
| `mod/CHANGES.tsv` | Before/after values for every file |
| `data/trucks.csv` | Trucks: prototype, vanilla, real, applied value, confidence, source |
| `data/addons.csv` | Addons/trailers: vanilla, applied value, full-load mass, reasoning |
| `data/sources/` | Raw research data, vanilla value exports, data from the older mod |
| `tools/` | Build and install scripts |

### Credits & disclaimer

- Some base-game values reference ElfVierzhen's older mod "Fuel capacities based on real data" v1.7 (`data/sources/elfvierzhen_v1.7.csv`).
- Scripts and data are released under the [MIT License](LICENSE). The XML files under `mod/` are modified game files, copyright Saber Interactive / Focus Entertainment, and are not covered by the MIT License.
- This is an unofficial fan mod; use at your own risk and always keep a backup.

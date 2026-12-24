# Physics & Circuit Simulation Resources (Opus 5.5 Related)

整理自 X 和相关来源的物理类、电路类、光学教学仿真资源，适合用于低代码平台搭建仿真教学平台（外部软件先仿真，再填充进平台）。

## 本地实验 · 一阶 RC 电路的阶跃响应

[示例脚本](examples/rc_step.py) 只需要 Python 3.8 以上版本的标准库。以下命令在仓库根目录运行。第一条生成参考曲线，第二条检查公式、单位换算和文件保护。

```bash
python examples/rc_step.py --out rc-model.csv
python -m unittest discover -s examples
```

默认电阻 10 kΩ、电容 10 μF、初始电压 0 V。施加理想 5 V 阶跃后，时间常数 τ = RC = 0.1 s，电容电压为 V(t) = 5(1 − exp(−t/τ))。在 0.1 s、0.2 s、0.4 s 处应分别读到约 3.16 V、4.32 V、4.91 V。试着把电阻减半，观察达到 3.16 V 的时间如何变化。

```bash
python examples/rc_step.py --resistance-ohm 5000 --capacitance-uf 10 --step-v 5 --intervals 100 --out rc-fast.csv
```

- CSV 表头固定为 `time_s,voltage_V`，单位为秒和伏特。每条曲线覆盖 0 到 5τ，包含两端，默认 101 个点。省略 `--out` 可直接查看输出。已有文件会保留。
- 从 [实验报告模板](https://github.com/yniantongtian-oss/engineering-latex-templates/tree/main/templates/lab-report) 取出 `samples.csv`，用 [波形对比工具](https://github.com/yniantongtian-oss/ti-cup-resources) 将四个示例点和默认参考曲线对齐，检查各点电压差。若采样点超出曲线时间范围，请检查秒和毫秒的换算。
- 参考曲线忽略信号源内阻、电容漏电和仪器负载。仿真数据和模板里的虚构点都不能作为实测结果，实际报告应单独存档原始波形和测试条件。

## 详细资源分类文件（推荐优先查看）

- [university-physics.md](university-physics.md) — 大学级物理仿真（Illini PhysicsSims、PhysicsHub、PhET、OpenStax 等）
- [optics-resources.md](optics-resources.md) — 光学、光子学、波光学高级仿真（VisuPhy、PhotonLab、optrace、镜头实验室等）
- [circuits-advanced.md](circuits-advanced.md) — 电路仿真工具与 AI+SPICE 方法（ngspice、Qucs-S、ltspice-mcp、Opus 验证流程）
- [opus-advanced-models.md](opus-advanced-models.md) — 高级 Opus 5.5 生成的交互仿真与模型（airsup.ai/lab、OpenPhysicsAI、Ryan Sael 等）

## 1. 交互式 3D 物理教学资源（强烈推荐 - Techartist）

用 Opus 5.5 + Three.js 构建的浏览器可交互 3D 课本/仿真：

- **GCSE/IGCSE 电学（Electricity）**  
  7 课：电荷、电流 → 插座插头等。  
  - X 帖：https://x.com/techartist_/status/2117659337057517831  
  - 官网：https://iamtechartist.com/

- **Every Joule（能量专题）**  
  完整 10 课：动能、重力势能、弹性、效率、发电站、能量守恒等。  
  - 官网：https://iamtechartist.com/every-joule/  
  - Lesson 1 GitHub：https://github.com/iamtechartist/every-joule-lesson1

- **光与光学**  
  反射、折射、透镜、眼睛、颜色 + A-level 干涉。

- **Moving Charges and Magnetism（电磁学）**  
  电流导线受力、电机原理等。

- **飞机如何飞行**  
  空气动力学 10 课。

官网主页：https://iamtechartist.com/

## 2. 真实电路设计 + SPICE 仿真（硬核模型）

- **模拟合成器完整项目**  
  Claude Code + Opus 5.5 从零设计：KiCad 原理图、**ngspice 仿真**、Python 行为模型、PCB、固件。  
  - 博客：https://cpldcpu.github.io/2026/11/14/touchsynth/  
  - GitHub（含仿真模型、netlist、报告）：https://github.com/cpldcpu/TouchSynth/

- **Opus 设计电路并用 SPICE 验证**  
  https://github.com/orgs/micropython/discussions/19680  
  例子：任意波形生成电路、模拟 Pong（BJT/运放）、超声波测距等，pySpice 代码。

- **Flux AI + Opus 5.5**  
  硬件/电路设计：https://www.flux.ai/p/blog/flux-opus-5-5

## 3. 推荐外部仿真工具（先仿真再填充）

| 工具 | 用途 | 链接 |
|------|------|------|
| Falstad Circuit Simulator / CircuitJS | 网页电路仿真（教学神器） | https://www.falstad.com/circuit/ |
| LTspice / ngspice / SPICE OPUS / Qucs-S | 专业电路仿真 | https://github.com/ra3xdh/qucs_s |
| PhET Interactive Simulations | 物理教学经典 | https://phet.colorado.edu/ |
| MATLAB / Simulink | 复杂物理/电路模型 | - |
| VisuPhy / PhotonLab | 光学与波光学 | https://www.visuphy.org/ |

## 4. 其他相关 Opus 5.5 仿真示例

- 机械键盘 3D 拆解仿真
- NVIDIA GPU 历代拆解
- PS5 手柄完整拆解
- 跳水物理仿真对比等
- 更多见 [opus-advanced-models.md](opus-advanced-models.md)

## 使用建议（低代码平台教学仿真平台）

1. 用外部工具（Falstad、LTspice、PhET、VisuPhy 等）先做好核心仿真实验。
2. 导出视频、数据、图表、动画，或直接嵌入浏览器仿真。
3. 填充进泛微 E10 / E-Builder 平台：
   - 页面嵌入视频/图片/iframe
   - 数据导入报表
   - 参数表单 + 预跑结果
   - AI 知识库讲解原理
   - 课程管理与流程
4. 用 Opus 5.5 生成定制交互 3D 解释器或 SPICE 验证电路，增强教学互动性。

---

整理时间：2026-11-18（已大幅扩展）  
用途：云端杯低代码+AI 平台应用搭建创新大赛 - 仿真教学平台参考

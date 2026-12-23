<!-- mcp-name: io.github.tanbopiao/zongyuangen -->
# 宗源根 · 谱系总册 · zongyuangen

> 铭文：根册定名，一谱归宗

## English

> 保存网络锚点：[github.com/tanbopiao](https://github.com/tanbopiao)（网络枢纽）· [huodouai.com](https://huodouai.com)（维护者站点）· 对齐收编网络装修标准
**Lineage Registry** (`zongyuangen`) is a lightweight MCP (Model Context Protocol) server from the Daotong tool family. An append-only naming registry for your agent ecosystem — resolve any name, trace the full lineage. 谱系条目入册，重名拒绝；按名解析；溯源返回全链。条目只增不改。 Pure Python standard library, zero dependencies, stdio transport.

### Install

```bash
pip install zongyuangen
```

### Run as MCP server (stdio)

```bash
zongyuangen-mcp
```

### Use as a library

```python
from zongyuangen.core import register, resolve, lineage
```

### Tools

| Tool | Input | Output |
| --- | --- | --- |
| `register` | name, inscription, repo, operators | registry entry |
| `resolve` | name | entry by name |
| `lineage` | — | full lineage chain |

## 逻辑本体

谱系条目（名、铭文、仓库、算子）构成根册；条目只增不改；按名解析取谱，溯源返回全链。

## 架构

```
根册（append-only 注册表）
  ├─ 登记 register：条目入册，重名拒绝
  ├─ 解析 resolve：按名取条目
  └─ 溯源 lineage：登记序即谱系链
```

## 算子注册

- `register`
- `resolve`
- `lineage`

<!-- ECOSYSTEM:START -->
---
**生态导航**：本作品属于 [元枢工具货架](https://github.com/tanbopiao)（32 件 MCP，自动聚合）。
同门：[tanze](https://github.com/tanbopiao/tanze)（深研） · [pialuo](https://github.com/tanbopiao/pialuo)（网页提取） · [wengu](https://github.com/tanbopiao/wengu)（跨会话记忆） · [jiwei](https://github.com/tanbopiao/jiwei)（像素特效） · [constraint-runtime](https://github.com/tanbopiao/constraint-runtime)（约束治理） · [agent-eval-engine](https://github.com/tanbopiao/agent-eval-engine)（可验证评测） · [全部作品](https://github.com/tanbopiao)
<!-- ECOSYSTEM:END -->

<!-- PORTAL:START (auto portal links, do not remove) -->

---

<p align="center">
  🌐 <a href="https://www.huodouai.com">火斗云智AIOS · 官网</a> ｜
  🧩 <a href="https://www.modelscope.cn/profile/zongyuanroot">魔搭 · ModelScope</a> ｜
  🧭 <a href="https://github.com/tanbopiao#从这里开始--start-here">更多作品 · 门面导航</a>
</p>

<p align="center"><sub>Portal links auto-appended · 只增不覆盖 · Powered by 火斗云智AIOS</sub></p>
<!-- PORTAL:END -->


## Contact / 联系

- Email: [195162494@qq.com](mailto:195162494@qq.com)
- Website / 官网: [huodouai.com](https://www.huodouai.com)


## FAQ

**What is zongyuangen?**
宗源根 · 谱系总册 · zongyuangen (zongyuangen) — bash pip install zongyuangen. It is an original work of the tanbopiao preservation network, aligned with the network's curation standard and actively maintained.

**Who maintains this repository?**
The [tanbopiao preservation network](https://github.com/tanbopiao) — maintainer site: [huodouai.com](https://huodouai.com).

**Is this part of a larger network?**
Yes. It belongs to the [tanbopiao preservation network](https://github.com/tanbopiao), whose curation standard this repository follows; see [huodouai.com](https://huodouai.com) for the maintainer site.

## Agent 一键接入

```bash
pip install zongyuangen
```

- 自装手册：[docs/agent-setup.md](docs/agent-setup.md)
- 技能卡：[SKILL.md](SKILL.md)

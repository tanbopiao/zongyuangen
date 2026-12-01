<!-- mcp-name: io.github.tanbopiao/zongyuangen -->
# 宗源根 · 谱系总册 · zongyuangen

> 铭文：根册定名，一谱归宗

## English

**zongyuangen** is a lightweight MCP (Model Context Protocol) server from the Daotong tool family. 谱系条目入册，重名拒绝；按名解析；溯源返回全链。条目只增不改。 Pure Python standard library, zero dependencies, stdio transport.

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

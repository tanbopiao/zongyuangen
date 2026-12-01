"""宗源根核心算子：谱系总册。铭文：根册定名，一谱归宗。"""
from __future__ import annotations
from typing import Any, Dict, List

_REGISTRY: List[Dict[str, Any]] = []
_NAMES: set = set()


def register(name: str, motto: str, repo: str, operators: List[str]) -> Dict[str, Any]:
    """登记：条目入册，只增不改；重名拒绝。"""
    if name in _NAMES:
        return {"ok": False, "reason": "duplicate_name"}
    entry = {"name": name, "motto": motto, "repo": repo, "operators": list(operators), "seq": len(_REGISTRY) + 1}
    _REGISTRY.append(entry)
    _NAMES.add(name)
    return {"ok": True, "entry": entry}


def resolve(name: str) -> Dict[str, Any]:
    """解析：按名取条目；查不到如实说空。"""
    for e in _REGISTRY:
        if e["name"] == name:
            return {"found": True, "entry": e}
    return {"found": False, "entry": None}


def lineage() -> List[Dict[str, Any]]:
    """溯源：登记序即谱系链，全册返回。"""
    return [dict(e) for e in _REGISTRY]


DISPATCH = {"register": register, "resolve": resolve, "lineage": lineage}
TOOLS_META = {
    "register": {"desc": "谱系条目入册（重名拒绝）", "schema": {"type": "object", "properties": {"name": {"type": "string"}, "motto": {"type": "string"}, "repo": {"type": "string"}, "operators": {"type": "array", "items": {"type": "string"}}}, "required": ["name", "motto", "repo", "operators"]}},
    "resolve": {"desc": "按名解析谱系条目", "schema": {"type": "object", "properties": {"name": {"type": "string"}}, "required": ["name"]}},
    "lineage": {"desc": "谱系溯源链（全册）", "schema": {"type": "object", "properties": {}}},
}

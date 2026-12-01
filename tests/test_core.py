from zongyuangen.core import register, resolve, lineage


def test_register_and_resolve():
    assert register("a", "铭文甲", "repo-a", ["op1"])["ok"]
    assert resolve("a")["found"]
    assert not resolve("missing")["found"]


def test_duplicate_rejected():
    register("dup", "铭", "r", [])
    assert not register("dup", "铭", "r", [])["ok"]


def test_lineage_order():
    register("l1", "m", "r", [])
    register("l2", "m", "r", [])
    chain = lineage()
    assert [e["seq"] for e in chain] == sorted(e["seq"] for e in chain)

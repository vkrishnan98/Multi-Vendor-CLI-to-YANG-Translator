from cli2yang import parse_command

def test_interface():
    cmd = "interface eth1 192.168.10.10 down"
    result = parse_command(cmd)

    assert result["interfaces"]["interface"][0]["name"] == "eth1"


def test_hostname():
    cmd = "hostname core-sw1"
    result = parse_command(cmd)

    assert result["system"]["hostname"] == "core-sw1"


def test_router_ospf():
    cmd = "router ospf 1"
    result = parse_command(cmd)

    assert result["routing"]["ospf"]["process-id"] == "1"

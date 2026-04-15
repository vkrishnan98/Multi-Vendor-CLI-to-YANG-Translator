import json

def parse_interface(cmd):
    return {
        "interfaces": {
            "interface": [{
                "name": cmd[1],
                "ip": cmd[2],
                "admin-status": cmd[3]
            }]
        }
    }

def parse_acl(cmd):
    return {
        "acl": {
            "entry": {
                "id": cmd[2],
                "action": cmd[3],
                "protocol": cmd[4]
            }
        }
    }

def parse_router(cmd):
    return {
        "routing": {
            "ospf": {
                "process-id": cmd[2]
            }
        }
    }

def parse_hostname(cmd):
    return {
        "system": {
            "hostname": cmd[1]
        }
    }

patterns = {
    "interface": parse_interface,
    "acl": parse_acl,
    "router": parse_router,
    "hostname": parse_hostname
}

command = input("Enter CLI command: ")
cmd = command.split()

if cmd[0] in patterns:
    result = patterns[cmd[0]](cmd)
    print(json.dumps(result, indent=2))
else:
    print("Unsupported command")

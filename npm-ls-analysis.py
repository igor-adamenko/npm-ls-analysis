import sys
import re
import json
from collections import OrderedDict

def strip_list_noempty(list):
    newlist = (item.strip() if hasattr(item, 'strip') else item for item in list)

    return [item for item in newlist if item != '']

def get_packages(list):
    splitted_list = map(lambda x: x.split('@'), list)

    packages = {}
    for l in splitted_list:
        name = l[0]
        version = l[1]
        
        if name in packages:
            if version in packages[name]['versions']:
                packages[name]['versions'][version] += 1
            else:
                packages[name]['versions'][version] = 1
                packages[name]['different'] += 1

            packages[name]['total'] += 1
        else:
            packages[name] = {'different': 1, 'total': 1, 'versions': {version: 1}}

    return packages

def main():
    args = sys.argv[1:]
    data = sys.stdin.readlines()
    data = strip_list_noempty(data)

    info = re.compile('[a-zA-Z0-9@_.-]+')

    packages = get_packages(map(lambda x: info.search(x).group(0), data))

    sort_keys = ['different', 'total']

    if len(args) and args[0] == '--total-first':
        sort_keys.reverse()

    sorted_packages_names = sorted(
        packages,
        key=lambda x: (packages[x][sort_keys[0]], packages[x][sort_keys[1]]),
        reverse=True
    )

    result = {
        'count': len(data),
        'packages': OrderedDict((name, packages[name]) for name in sorted_packages_names)
    }

    print json.dumps(result, indent=2)

main()

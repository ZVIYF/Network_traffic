import checks

def label_big_requests(records:list):
    return [(r, ["Normal"]) if int(r[-1]) < checks.big_request else (r, ["Large"]) for r in records]

for r in label_big_requests(checks.my_file):
    print(r)

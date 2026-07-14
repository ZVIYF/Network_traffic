import csv

def load_log_from_file(path):
    with open(path, "r") as csvfile:
        reader = csv.reader(csvfile)
        return [r for r in reader]

# print(load_log_from_file("network_traffic.log"))

# # # # # # # #

def identify_external_address(records:list)->list:
    return [r for r in records if r[1].startswith(("10.", "192.168."))]

# print(identify_external_address(load_log_from_file("network_traffic.log")))

# # # # # # # #

def identify_suspicious_ports(records:list)->list:
    suspicious_ports = ["22", "23", "3389"]
    return [r for r in records if r[3] in suspicious_ports]

# print(identify_suspicious_ports(load_log_from_file("network_traffic.log")))

# # # # # # # # #


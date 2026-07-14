from config import big_request, suspicious_ports, internal
import reader
my_file = reader.load_log_from_file("network_traffic.log")

def identify_external_address(records:list)->list:
    return [r for r in records if not r[1].startswith(internal)]

# print(identify_external_address(my_file))

# # # # # # # #

def identify_suspicious_ports(records:list)->list:
    return [r for r in records if r[3] in suspicious_ports]

# for r in identify_suspicious_ports(my_file):
#     print(r)

# # # # # # # #

def check_size(records)->list:
    return [r for r in records if int(r[-1]) > big_request]

# for r in check_size(my_file):
#     print(r)

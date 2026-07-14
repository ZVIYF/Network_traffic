import csv

def load_log_from_file(path):
    with open(path, "r") as csvfile:
        reader = csv.reader(csvfile)
        return [r for r in reader]

# print(load_log_from_file("network_traffic.log"))

# # # # # # # #



def parse_input(filename):
    with open(filename) as f:
        data = f.readlines()
        sanitized_data = [line.replace("\n", "") for line in data]
        return sanitized_data
import json
import argparse

class LogAnalyzer:
    def __init__(self, file_name, output_file):
        self.file_name = file_name
        self.output_file = output_file

    def read_logs(self):
        # file = open('app.log', 'r')
        # file.readlines()
        # file.close()
        try:
            with open(self.file_name, 'r') as file:
                return file.readlines()
        except FileNotFoundError:
            print("File not found")
            return []

    def analyze(self):
        log_count = {
            "INFO": 0,
            "WARNING": 0,
            "ERROR": 0
        }
        lines = self.read_logs()
        for i in lines:
            if "INFO" in i:
                log_count.update({"INFO": log_count["INFO"] + 1})
            elif "WARNING" in i:
                log_count.update({"WARNING": log_count["WARNING"] + 1})
            elif "ERROR" in i:
                log_count.update({"ERROR": log_count["ERROR"] + 1})
            else:
                pass
        return log_count

    def write_summary(self):
        data = self.analyze()
        with open(self.output_file, 'w') as f:
            json.dump(data, f, indent=4)

parse = argparse.ArgumentParser()
parse.add_argument("--file", required=True, help="log file to analyze")
parse.add_argument("--out", default="summary.json", help="where to save the counts")
args = parse.parse_args()

log_1 = LogAnalyzer(args.file, args.out)
log_1.write_summary()

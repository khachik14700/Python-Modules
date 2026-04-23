from typing import Any
from abc import ABC, abstractmethod


class DataProcessor(ABC):

    @abstractmethod
    def process(self, data: Any) -> str:
        pass

    @abstractmethod
    def validate(self, data: Any) -> bool:
        pass

    def format_output(self, result: str) -> str:
        return result


class NumericProcessor(DataProcessor):

    def process(self, data: Any) -> str:
        try:
            if not self.validate(data):
                raise ValueError("Invalid numeric data")
            count = 0
            data_sum = 0
            aver = 0
            for i in data:
                count += 1
                data_sum += i
            if count != 0:
                aver = data_sum / count
            result = (f"Processed {count} numeric values, "
                      f"sum={data_sum}, avg={aver:.1f}")
            return self.format_output(result)
        except ValueError as er:
            return str(er)

    def validate(self, data: Any) -> bool:
        t = type(data)
        if t != list:
            return False
        for i in data:
            if (type(i) is not int) and (type(i) is not float):
                return False
        return True


class TextProcessor(DataProcessor):

    def process(self, data: Any) -> str:
        try:
            if not self.validate(data):
                raise ValueError("Invalid text data")
            len_str = len(data)
            splited = data.split()
            count = len(splited)
            result = f"Processed text: {len_str} characters, {count} words"
            return self.format_output(result)
        except ValueError as er:
            return str(er)

    def validate(self, data: Any) -> bool:
        if type(data) is not str:
            return False
        else:
            data = data.strip()
            if len(data) == 0:
                return False
        return True


class LogProcessor(DataProcessor):

    def process(self, data: Any) -> str:
        try:
            if not self.validate(data):
                raise ValueError("Invalid log data")
            level, message = data.split(":", 1)
            level = level.strip()
            message = message.strip()
            if level == "ERROR":
                pref = "[ALERT]"
            elif level == "INFO":
                pref = "[INFO]"
            elif level == "WARNING":
                pref = "[WARNING]"
            result = f"{pref} {level} level detected: {message}"
            return self.format_output(result)
        except ValueError as er:
            return str(er)

    def validate(self, data: Any) -> bool:
        if type(data) is not str:
            return False
        if data.count(":") > 0:
            splited = data.split(":", 1)
            if len(splited) != 2:
                return False
            level, massage = splited
            level = level.strip()
            if level not in ["ERROR", "INFO", "WARNING"]:
                return False
            massage = massage.strip()
            if len(massage) == 0:
                return False
            return True
        return False

    def format_output(self, result: str) -> str:
        ret = super().format_output(result)
        return ret


if __name__ == "__main__":

    print("=== CODE NEXUS - DATA PROCESSOR FOUNDATION ===\n")
    print("Initializing Numeric Processor...")
    num = NumericProcessor()
    num_data = [1, 2, 3, 4, 5]
    print(f"Processing data: {num_data}")
    if num.validate(num_data):
        print("Validation: Numeric data verified")
        res = num.process(num_data)
        print(f"Output: {res}")

    print("\nInitializing Text Processor...")
    txt = TextProcessor()
    text_data = "Hello Nexus World"
    print(f'Processing data: "{text_data}"')
    if txt.validate(text_data):
        print("Validation: Text data verified")
        res = txt.process(text_data)
        print(f"Output: {res}")

    print("\nInitializing Log Processor...")
    log_data = "ERROR: Connection timeout"
    log = LogProcessor()
    print(f'Processing data: "{log_data}"')
    if log.validate(log_data):
        print("Validation: Log entry verified")
        res = log.process(log_data)
        print(f"Output: {res}")

    print("\n=== Polymorphic Processing Demo ===\n")
    print("Processing multiple data types through same interface...")
    proc_list = [num, txt, log]
    data_list = [[2, 2, 2], "barev luysss", "INFO: System ready"]
    for i in range(1, 4):
        print(f"Result {i}: {proc_list[i - 1].process(data_list[i - 1])}")

    print("\nFoundation systems online. Nexus ready for advanced streams.")

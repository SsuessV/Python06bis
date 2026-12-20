from abc import ABC, abstractmethod
import typing


class DataProcessor(ABC):
    def __init__(self) -> None:
        self.storage: list[str] = []
        self.index = 0

    @abstractmethod
    def validate(self, data: typing.Any) -> bool:
        pass

    @abstractmethod
    def ingest(self, data: typing.Any) -> None:
        pass

    def output(self) -> tuple[int, str]:
        if not self.storage:
            raise StopIteration

        result = (self.index, self.storage.pop(0))
        self.index += 1
        return result


class NumericProcessor(DataProcessor):
    def validate(self, data: typing.Any) -> bool:
        if isinstance(data, (int, float)):
            return True
        if isinstance(data, list):
            return all(isinstance(item, (int, float)) for item in data)
        return False

    def ingest(self, data: int | float | list[int | float]) -> None:
        if not self.validate(data):
            raise ValueError("Improper numeric data")

        if isinstance(data, (int, float)):
            listed_data = [data]
        else:
            listed_data = list(data)

        convert_to_str = [str(item) for item in listed_data]
        self.storage.extend(convert_to_str)


class TextProcessor(DataProcessor):
    def validate(self, data: typing.Any) -> bool:
        if isinstance(data, str):
            return True
        if isinstance(data, list):
            return all(isinstance(item, str) for item in data)
        return False

    def ingest(self, data: str | list[str]) -> None:
        if not self.validate(data):
            raise ValueError("Improper text data")

        if isinstance(data, str):
            listed_data = [data]
        else:
            listed_data = list(data)
        self.storage.extend(listed_data)


class LogProcessor(DataProcessor):
    def validate(self, data: typing.Any) -> bool:
        if isinstance(data, dict):
            return all(isinstance(key, str) and
                       isinstance(value, str) for key, value in data.items())
        if isinstance(data, list):
            return all(self.validate(item) for item in data)
        return False

    def ingest(self, data: dict[str, str] | list[dict[str, str]]) -> None:
        if not self.validate(data):
            raise ValueError("Improper log data")
        if isinstance(data, dict):
            listed_data = [data]
        else:
            listed_data = list(data)

        convert_to_str = [
            f"{item['log_level']}: {item['log_message']}"
            for item in listed_data]
        self.storage.extend(convert_to_str)


if __name__ == '__main__':
    print("=== Code Nexus - Data Processor ===")
    print()
    print("Trying Numeric Processor...")
    num_processor = NumericProcessor()
    print(f" Trying to validate input '42': {num_processor.validate(42)}")
    print(f" Trying to validate input 'Hello': "
          f"{num_processor.validate('Hello')}")
    print(" Test invalid ingestion of string 'foo' without prior validation:")
    try:
        num_processor.ingest("foo")
    except ValueError as e:
        print(f" Got exception: {e}")
    print(" Processing data: [1, 2, 3, 4, 5]")
    num_processor.ingest([1, 2, 3, 4, 5])
    print(" Extracting 3 values...")
    for _ in range(3):
        index, value = num_processor.output()
        print(f" Numeric value {index}: {value}")
    print()
    print("Trying Text Processor...")
    txt_processor = TextProcessor()
    print(f" Trying to validate input '42': {txt_processor.validate(42)}")
    print(" Processing data: ['Hello', 'Nexus', 'World']")
    txt_processor.ingest(["Hello", "Nexus", "World"])
    print(" Extracting 1 value...")
    index, value = txt_processor.output()
    print(f" Text value {index}: {value}")

    print()
    print("Trying Log Processor...")
    log_processor = LogProcessor()
    print(f" Trying to validate input 'Hello': "
          f"{log_processor.validate('Hello')}")
    data = [{'log_level': 'NOTICE', 'log_message': 'Connection to server'},
            {'log_level': 'ERROR', 'log_message': 'Unauthorized access!!'}]
    print(f" Processing data: {data}")
    log_processor.ingest(data)
    print(" Extracting 2 values...")
    for _ in range(2):
        index, value = log_processor.output()
        print(f" Log entry {index}: {value}")

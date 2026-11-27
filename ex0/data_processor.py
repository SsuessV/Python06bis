from abc import ABC, abstractmethod
from typing import Any

class DataProcessor(ABC):
    def __init__(self):
        self.storage = []
        self.index = 0

    @abstractmethod
    def validate(self, data: Any) -> bool:
        pass
    
    @abstractmethod
    def ingest(self, data: Any) -> None:
        pass

    def output(self) -> tuple[int, str]:
        if not self.storage:
            raise StopIteration
        result = (self.index, self.storage.pop(0))
        self.index += 1
        return result


class NumericProcessor(DataProcessor):
    def validate(self, data: Any) -> bool:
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
    def validate(self, data: Any) -> bool:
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
    pass

if __name__ == '__main__':
    print("=== Code Nexus - Data Processor ===")
    print()
    print("Trying Numeric Processor...")
    processor = NumericProcessor()
    print(f" Trying to validate input '42': {processor.validate(42)}")
    print(f" Trying to validate input 'Hello': {processor.validate('Hello')}")

    print()
    print("Trying Text Processor...")
    processor = TextProcessor()
    print(f" Trying to validate input '42': {processor.validate(42)}")
    print(f" Processing data: ['Hello', 'Nexus', 'World']")
    processor.ingest(["Hello", "Nexus", "World"])
    print(f" Extracting 1 value...")
    index, value = processor.output()
    print(f" Text value {index}: {value}")

    print()
    print("Trying Log Processor...")
    processor = LogProcessor()
    print(f" Trying to validate input 'Hello': {processor.validate(42)}")
    print(f" Processing data: ['Hello', 'Nexus', 'World']")
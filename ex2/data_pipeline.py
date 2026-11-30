from abc import ABC, abstractmethod
import typing


class DataProcessor(ABC):
    def __init__(self) -> None:
        self.storage: list[str] = []
        self.index = 0
        self.total_processed = 0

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
        self.total_processed += len(convert_to_str)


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
        self.total_processed += len(listed_data)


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

        convert_to_str = [f"{item['log_level']}: {item['log_message']}"
                          for item in listed_data]
        self.storage.extend(convert_to_str)
        self.total_processed += len(convert_to_str)


class ExportPlugin(typing.Protocol):
    def process_output(self, data: list[tuple[int, str]]) -> None:
        ...


class DataStream:
    def __init__(self) -> None:
        self.processors: list[typing.Any] = []

    def register_processor(self, proc: DataProcessor) -> None:
        self.processors.append(proc)

    def process_stream(self, stream: list[typing.Any]) -> None:
        for item in stream:
            processed = False

            for proc in self.processors:
                if proc.validate(item):
                    proc.ingest(item)
                    processed = True
                    break

            if not processed:
                print(f"DataStream error - "
                      f"Can't process element in stream: {item}")

    def print_processors_stats(self) -> None:
        if not self.processors:
            print("No processor found, no data")
            return

        for proc in self.processors:
            name = proc.__class__.__name__.replace('Processor', ' Processor')

            print(f"{name}: total {proc.total_processed} items processed, "
                  f"Remaining {len(proc.storage)} on processor")

    def output_pipeline(self, nb: int, plugin: ExportPlugin) -> None:
        for proc in self.processors:
            data = []

            for _ in range(nb):
                try:
                    item = proc.output()
                    data.append(item)
                except StopIteration:
                    break

            if data:
                plugin.process_output(data)


class CSVExporter:
    def process_output(self, data: list[tuple[int, str]]) -> None:
        values = []

        for num, name in data:
            values.append(name)

        print("CSV Output:")
        print(",".join(values))


class JSONExporter:
    def process_output(self, data: list[tuple[int, str]]) -> None:
        print("JSON Output:")

        items = []

        for num, name in data:
            items.append(f'"item_{num}": "{name}"')

        print("{" + ", ".join(items) + "}")


if __name__ == '__main__':
    print("=== Code Nexus - Data Pipeline ===")
    print()
    print("Initialize Data Stream...")
    print()
    data_stream = DataStream()
    print("=== DataStream statistics ===")
    print("No processor found, no data")
    print()
    print("Registering Processors")
    num_processor = NumericProcessor()
    txt_processor = TextProcessor()
    log_processor = LogProcessor()

    data_stream.register_processor(num_processor)
    data_stream.register_processor(txt_processor)
    data_stream.register_processor(log_processor)

    print()
    stream = [
        "Hello world",
        [3.14, -1, 2.71],
        [
            {"log_level": "WARNING",
             "log_message": "Telnet access! Use ssh instead"},
            {"log_level": "INFO",
             "log_message": "User wil is connected"}
        ],
        42,
        ["Hi", "five"]
    ]
    print(f"Send first batch of data on stream: {stream}")
    data_stream.process_stream(stream)
    print()
    print("=== DataStream statistics ===")
    data_stream.print_processors_stats()
    print()
    print("Send 3 processed data from each processor to a CSV plugin:")
    data_stream.output_pipeline(3, CSVExporter())
    print()
    print("=== DataStream statistics ===")
    data_stream.print_processors_stats()
    print()
    stream2 = [
        21,
        ["I love AI", "LLMs are wonderful", "Stay healthy"],
        [
            {"log_level": "ERROR",
             "log_message": "500 server crash"},
            {"log_level": "NOTICE",
             "log_message": "Certificate expires in 10 days"}
        ],
        [32, 42, 64, 84, 128, 168],
        "World hello"
    ]
    print(f"Send another batch of data: {stream2}")
    data_stream.process_stream(stream2)
    print()
    print("== DataStream statistics ==")
    data_stream.print_processors_stats()
    print()
    print("Send 5 processed data from each processor to a JSON plugin:")
    data_stream.output_pipeline(5, JSONExporter())
    print()
    print("== DataStream statistics ==")
    data_stream.print_processors_stats()

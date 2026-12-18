from typing import Any
from abc import ABC, abstractmethod


class DataProcessor(ABC):

    def __init__(self) -> None:
        self._data: list[str] = []
        self._total_processed: int = 0

    @abstractmethod
    def validate(self, data: Any) -> bool:
        pass

    @abstractmethod
    def ingest(self, data: Any) -> None:
        pass

    def output(self) -> tuple[int, str]:
        if not self._data:
            raise IndexError("No data available to output")
        rank = self._total_processed - len(self._data)
        value = self._data.pop(0)
        return (rank, value)

    def _process_item(self, item: str) -> None:
        self._data.append(item)
        self._total_processed += 1


class NumericProcessor(DataProcessor):
    def validate(self, data: Any) -> bool:
        if isinstance(data, (int, float)) and not isinstance(data, bool):
            return True
        elif isinstance(data, list) and len(data) > 0 and all(
            isinstance(elem, (int, float)) and not isinstance(elem, bool)
            for elem in data
        ):
            return True
        else:
            return False

    def ingest(self, data: int | float | list[int | float]) -> None:
        if not self.validate(data):
            raise ValueError("Improper numeric data")
        print(f"Processing data: {data}")
        items = data if isinstance(data, list) else [data]
        for num in items:
            self._process_item(str(num))


class TextProcessor(DataProcessor):
    def validate(self, data: Any) -> bool:
        if isinstance(data, str):
            return True
        elif isinstance(data, list) and len(data) > 0 and all(
            isinstance(elem, str) for elem in data
        ):
            return True
        else:
            return False

    def ingest(self, data: str | list[str]) -> None:
        if not self.validate(data):
            raise ValueError("Improper text data")
        print(f"Processing data: {data}")
        items = data if isinstance(data, list) else [data]
        for text in items:
            self._process_item(text)


if __name__ == "__main__":
    print("=== Code Nexus - Data Processor ===\n")
    print("Testing Numeric Processor...")
    num_process = NumericProcessor()
    print(f"Trying to validate input '42': {num_process.validate(42)}")
    print(f"Trying to validate input 'Hello': {num_process.validate('Hello')}")
    print("Test invalid ingestion of string 'foo' without prior validation:")
    try:
        num_process.ingest("foo")
    except ValueError as e:
        print(f"Got exception: {e}")
    num_process.ingest([1, 2, 3, 4, 5])
    print("Extracting 3 values...")
    for _ in range(3):
        rank, value = num_process.output()
        print(f"Numeric value {rank}: {value}")
    
    print("\nTesting Text Processor...")
    text_process = TextProcessor()
    print(f"Trying to validate input '42': {text_process.validate(42)}")
    text_process.ingest(["Hello", "Nexus", "World"])
    print("Extracting 1 value...")
    rank, value = text_process.output()
    print(f"Text value {rank}: {value}")
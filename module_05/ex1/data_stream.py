from typing import Any, List, Dict, Union, Optional
from abc import ABC, abstractmethod


class DataStream(ABC):

    def __init__(self, stream_id: str) -> None:
        self._stream_id = stream_id

    @abstractmethod
    def process_batch(self, data_batch: List[Any]) -> str:
        pass

    def filter_data(self, data_batch: List[Any],
                    criteria: Optional[str] = None) -> List[Any]:
        if criteria is None:
            return data_batch
        else:
            return data_batch

    def get_stats(self) -> Dict[str, Union[str, int, float]]:
        return {"stream_id": self._stream_id, "type": self.__class__.__name__}


class SensorStream(DataStream):

    def __init__(self, stream_id: str) -> None:
        super().__init__(stream_id)

    def process_batch(self, data_batch: List[str]) -> str:
        if isinstance(data_batch, list):
            total = 0
            count = 0
            aver = 0
            tmp_count = 0
            for data in data_batch:
                try:
                    if not isinstance(data, str):
                        raise ValueError("not string")
                    ls = data.split(":")
                    if len(ls) == 2:
                        name, tmp = ls
                        if name == "temp":
                            total += float(tmp)
                            tmp_count += 1
                        count += 1
                    else:
                        raise ValueError("give ex temp:22.5")
                except ValueError as er:
                    print(f"Error: {er}")
            if tmp_count:
                aver = total / tmp_count
            result = (f"Sensor analysis: {count} readings processed, "
                      f"avg temp: {aver:.1f}°C")
            return result
        else:
            return "Invalid sensor batch"

    def filter_data(self, data_batch: List[str],
                    criteria: Optional[str] = None) -> List[Any]:
        if criteria is None:
            return data_batch
        else:
            if isinstance(data_batch, list):
                filtered = []
                for data in data_batch:
                    try:
                        if not isinstance(data, str):
                            raise ValueError("not string")
                        ls = data.split(":")
                        if len(ls) == 2:
                            name, tmp = ls
                            if criteria == "temp":
                                if name == criteria:
                                    filtered.append(data)
                            elif criteria == "critical":
                                if name == "temp" and float(tmp) > 30:
                                    filtered.append(data)
                        else:
                            raise ValueError("give ex temp:22.5")
                    except ValueError as er:
                        print(f"Error: {er}")
                return filtered
            else:
                print("provide List")
                return []

    def get_stats(self) -> Dict[str, Union[str, int, float]]:
        dic = super().get_stats()
        dic["domain"] = "Environmental Data"
        return dic

    def process_summary(self, data_batch: List[str]) -> str:
        if isinstance(data_batch, list):
            count = 0
            for data in data_batch:
                try:
                    if not isinstance(data, str):
                        raise ValueError("not string")
                    ls = data.split(":")
                    if len(ls) == 2:
                        name, tmp = ls
                        tmp = float(tmp)
                        count += 1
                    else:
                        raise ValueError("give ex temp:22.5")
                except ValueError as er:
                    print(f"Error: {er}")
            result = (f"Sensor data: {count} readings processed")
            return result
        else:
            return "Invalid sensor batch"


class TransactionStream(DataStream):

    def __init__(self, stream_id: str) -> None:
        super().__init__(stream_id)

    def process_batch(self, data_batch: List[str]) -> str:
        if isinstance(data_batch, list):
            count = 0
            net_flow = 0
            for data in data_batch:
                try:
                    if not isinstance(data, str):
                        raise ValueError("not string")
                    ls = data.split(":")
                    if len(ls) == 2:
                        name, val = ls
                        val = float(val)
                        if name == "buy":
                            net_flow += val
                        elif name == "sell":
                            net_flow -= val
                        count += 1
                    else:
                        raise ValueError("give ex buy:100")
                except ValueError as er:
                    print(f"Error: {er}")
            if net_flow >= 0:
                result = (f"Transaction analysis: {count} operations, "
                          f"net flow: +{net_flow:.1f} units")
            else:
                result = (f"Transaction analysis: {count} operations, "
                          f"net flow: {net_flow:.1f} units")
            return result
        else:
            return "Invalid transaction batch"

    def filter_data(self, data_batch: List[str],
                    criteria: Optional[str] = None) -> List[Any]:
        if criteria is None:
            return data_batch
        else:
            if isinstance(data_batch, list):
                filtered = []
                for data in data_batch:
                    try:
                        if not isinstance(data, str):
                            raise ValueError("not string")
                        ls = data.split(":")
                        if len(ls) == 2:
                            name, val = ls
                            if criteria == "buy" or criteria == "sell":
                                if name == criteria:
                                    filtered.append(data)
                            elif criteria == "large":
                                if float(val) > 100:
                                    filtered.append(data)
                        else:
                            raise ValueError("give ex sell:75")
                    except ValueError as er:
                        print(f"Error: {er}")
                return filtered
            else:
                print("provide List")
                return []

    def get_stats(self) -> Dict[str, Union[str, int, float]]:
        dic = super().get_stats()
        dic["domain"] = "Financial Data"
        return dic

    def process_summary(self, data_batch: List[str]) -> str:
        if isinstance(data_batch, list):
            count = 0
            for data in data_batch:
                try:
                    if not isinstance(data, str):
                        raise ValueError("not string")
                    ls = data.split(":")
                    if len(ls) == 2:
                        name, val = ls
                        val = float(val)
                        count += 1
                    else:
                        raise ValueError("give ex buy:100")
                except ValueError as er:
                    print(f"Error: {er}")
            result = (f"Transaction data: {count} operations processed")
            return result
        else:
            return "Invalid transaction batch"


class EventStream(DataStream):

    def __init__(self, stream_id: str) -> None:
        super().__init__(stream_id)

    def process_batch(self, data_batch: List[str]) -> str:
        if isinstance(data_batch, list):
            count = 0
            error_count = 0
            for data in data_batch:
                try:
                    if not isinstance(data, str):
                        raise ValueError("not string")
                    count += 1
                    if data == "error":
                        error_count += 1
                except ValueError as er:
                    print(f"Error: {er}")
            result = (f"Event analysis: {count} events, "
                      f"{error_count} error detected")
            return result
        else:
            return "Invalid event batch"

    def filter_data(self, data_batch: List[str],
                    criteria: Optional[str] = None) -> List[Any]:
        if criteria is None:
            return data_batch
        else:
            if isinstance(data_batch, list):
                filtered = []
                for data in data_batch:
                    try:
                        if not isinstance(data, str):
                            raise ValueError("not string")
                        if criteria == "error":
                            if data == "error":
                                filtered.append(data)
                        elif criteria == "normal":
                            if data != "error":
                                filtered.append(data)
                        else:
                            raise ValueError("give ex [login, error, logout]")
                    except ValueError as er:
                        print(f"Error: {er}")
                return filtered
            else:
                print("provide List")
                return []

    def get_stats(self) -> Dict[str, Union[str, int, float]]:
        dic = super().get_stats()
        dic["domain"] = "System Events"
        return dic

    def process_summary(self, data_batch: List[str]) -> str:
        if isinstance(data_batch, list):
            count = 0
            for data in data_batch:
                try:
                    if not isinstance(data, str):
                        raise ValueError("not string")
                    count += 1
                except ValueError as er:
                    print(f"Error: {er}")
            result = (f"Event data: {count} events processed")
            return result
        else:
            return "Invalid event batch"


class StreamProcessor:

    def __init__(self) -> None:
        self._streams = {}

    def add_stream(self, stream: DataStream) -> None:
        self._streams[stream._stream_id] = stream

    def process_all(self, batches: Dict[str, List[Any]]) -> List[str]:
        results = []
        for stream_id, stream in self._streams.items():
            batch = batches.get(stream_id)
            if batch is not None:
                results.append(stream.process_batch(batch))
        return results

    def process_all_summary(self, batches: Dict[str, List[Any]]) -> List[str]:
        results = []
        for stream_id, stream in self._streams.items():
            batch = batches.get(stream_id)
            if batch is not None:
                results.append(stream.process_summary(batch))
        return results

    def get_all_stats(self) -> List[Dict[str, Union[str, int, float]]]:
        results = []
        for stream_id, stream in self._streams.items():
            results.append(stream.get_stats())
        return results


if __name__ == "__main__":
    print("=== CODE NEXUS - POLYMORPHIC STREAM SYSTEM ===\n")
    ss = SensorStream("SENSOR_001")
    ts = TransactionStream("TRANS_001")
    es = EventStream("EVENT_001")

    batch_ss = ["temp:22.5", "humidity:65", "pressure:1013"]
    batch_ts = ["buy:100", "sell:150", "buy:75"]
    batch_es = ["login", "error", "logout"]

    print("Initializing Sensor Stream...")
    dic = ss.get_stats()
    print(f"Stream ID: {dic['stream_id']}, Type: {dic['domain']}")
    print(f"Processing sensor batch: {batch_ss}")
    print(ss.process_batch(batch_ss))

    print("\nInitializing Transaction Stream...")
    dic = ts.get_stats()
    print(f"Stream ID: {dic['stream_id']}, Type: {dic['domain']}")
    print(f"Processing transaction batch: {batch_ts}")
    print(ts.process_batch(batch_ts))

    print("\nInitializing Event Stream...")
    dic = es.get_stats()
    print(f"Stream ID: {dic['stream_id']}, Type: {dic['domain']}")
    print(f"Processing event batch: {batch_es}")
    print(es.process_batch(batch_es))

    print("\n=== Polymorphic Stream Processing ===")
    print("Processing mixed stream types through unified interface...")

    sp = StreamProcessor()
    sp.add_stream(ss)
    sp.add_stream(ts)
    sp.add_stream(es)

    batch_ss_fil = ["temp:105", "temp:1013"]
    batch_ts_fil = ["buy:100", "sell:150", "buy:75", "sell:10"]
    batches = {"SENSOR_001": batch_ss_fil, "TRANS_001": batch_ts_fil,
               "EVENT_001": batch_es}

    result = sp.process_all_summary(batches)
    print("\nBatch 1 Results:")
    for proces in result:
        print("-", proces)

    print("\nStream filtering active: High-priority data only")
    res1 = ss.filter_data(batch_ss_fil, "critical")
    res2 = ts.filter_data(batch_ts_fil, "large")
    print(f"Filtered results: {len(res1)} critical sensor alerts, "
          f"{len(res2)} large transaction")
    print("\nAll streams processed successfully. Nexus throughput optimal.")

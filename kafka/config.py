from dataclasses import dataclass

@dataclass
class KafkaCommonConfig:
    bootstrap_servers: list[str]



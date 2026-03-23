import os
from dataclasses import dataclass

@dataclass
class Config:
    NEO4J_URI: str = os.getenv("NEO4J_URI", "bolt://localhost:7687")
    NEO4J_USER: str = os.getenv("NEO4J_USER", "neo4j")
    NEO4J_PASSWORD: str = os.getenv("NEO4J_PASSWORD", "password")
    
    GRAMMAR_PATH: str = os.path.join(os.path.dirname(__file__), "grammars")
    
config = Config()

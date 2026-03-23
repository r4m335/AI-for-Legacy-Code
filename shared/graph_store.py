from neo4j import GraphDatabase
import logging
from .config import config

class GraphStore:
    def __init__(self):
        self.driver = GraphDatabase.driver(
            config.NEO4J_URI, 
            auth=(config.NEO4J_USER, config.NEO4J_PASSWORD)
        )

    def close(self):
        self.driver.close()

    def create_node(self, label, properties):
        with self.driver.session() as session:
            session.execute_write(self._create_node_tx, label, properties)

    @staticmethod
    def _create_node_tx(tx, label, properties):
        query = f"CREATE (n:{label} $props) RETURN n"
        tx.run(query, props=properties)

    def create_relationship(self, from_node_id, to_node_id, rel_type):
        with self.driver.session() as session:
            session.execute_write(self._create_rel_tx, from_node_id, to_node_id, rel_type)

    @staticmethod
    def _create_rel_tx(tx, from_id, to_id, rel_type):
        query = (
            "MATCH (a), (b) "
            "WHERE id(a) = $from_id AND id(b) = $to_id "
            f"CREATE (a)-[r:{rel_type}]->(b) "
            "RETURN r"
        )
        tx.run(query, from_id=from_id, to_id=to_id)

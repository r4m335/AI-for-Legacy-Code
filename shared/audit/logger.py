import json
import time
from datetime import datetime
from typing import Any, List, Dict

class AuditLogger:
    def __init__(self, log_file="transformation_audit.log"):
        self.log_file = log_file

    def log(self, step: str, action: str, details: Any):
        """Record an auditable event in the transformation lifecycle."""
        entry = {
            "timestamp": datetime.now().isoformat(),
            "step": step,
            "action": action,
            "details": details,
            "integrity_hash": hash(str(details)) # Simple simulation of a hash
        }
        
        with open(self.log_file, 'a') as f:
            f.write(json.dumps(entry) + "\n")
        
        print(f"[AUDIT] {step}: {action} recorded.")

    def get_logs(self) -> List[Dict[str, Any]]:
        logs: List[Dict[str, Any]] = []
        try:
            with open(self.log_file, 'r') as f:
                for line in f:
                    logs.append(json.loads(line))
        except FileNotFoundError:
            pass
        return logs

import time

class Orchestrator:
    def __init__(self):
        self.steps = ["Parse", "Extract IR", "Decompose", "Generate Artifacts", "Map Data"]
        self.status = {}

    def execute_pipeline(self, source_path):
        """Simulate execution of the full transformation pipeline."""
        print(f"Starting orchestration for: {source_path}")
        
        for step in self.steps:
            self.status[step] = "RUNNING"
            print(f"Executing step: {step}...")
            time.sleep(0.5)  # Simulate work
            self.status[step] = "COMPLETED"
            
        print("Pipeline execution finished successfully.")
        return self.status

    def get_progress(self):
        return self.status

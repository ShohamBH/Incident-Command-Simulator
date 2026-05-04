
import random
from langchain.tools import tool

@tool
def analyze_logs(service_name: str) -> str:
	"""Analyzes the logs of a given service to find errors or warnings."""
	log_samples = [
		f"Error: Memory leak detected in {service_name}",
		f"Warning: High latency observed in {service_name}",
		f"Info: {service_name} running smoothly.",
		f"Error: Authentication failure in {service_name}",
		f"Warning: Disk usage high for {service_name}",
		f"Error: Unexpected shutdown of {service_name}"
	]
	return random.choice(log_samples)

@tool
def check_system_metrics() -> dict:
	"""Checks and returns simulated CPU and RAM usage metrics for the system."""
	metrics = {
		"cpu_percent": random.randint(1, 100),
		"ram_percent": random.randint(1, 100)
	}
	return metrics

@tool
def restart_service(service_name: str) -> str:
	"""Restarts the specified service and returns a confirmation message."""
	return f"Service '{service_name}' has been restarted successfully."

@tool
def send_incident_report(incident_summary: str) -> str:
	"""Sends an incident report email to the manager with the provided summary."""
	# Simulate sending an email (no real email sent)
	return f"Incident report sent to manager: {incident_summary}"

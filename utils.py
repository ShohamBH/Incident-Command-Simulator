

import os
from colorama import init, Fore, Style

init(autoreset=True)

def print_section_header(title: str):
	"""
	Print a large, clear, colored section header to the terminal.
	"""
	border = '=' * (len(title) + 12)
	print(Fore.MAGENTA + Style.BRIGHT + border)
	print(Fore.MAGENTA + Style.BRIGHT + f"     {title.upper()}     ")
	print(Fore.MAGENTA + Style.BRIGHT + border + Style.RESET_ALL)

def save_incident_report(incident_type: str, cto_summary: str):
	"""
	Save the final CTO report to 'logs/incident_report.txt'. Create the 'logs' folder if it doesn't exist.
	"""
	logs_dir = os.path.join(os.getcwd(), "logs")
	if not os.path.exists(logs_dir):
		os.makedirs(logs_dir)
	report_path = os.path.join(logs_dir, "incident_report.txt")
	with open(report_path, 'w', encoding='utf-8') as f:
		f.write(f"Incident Type: {incident_type}\n\n")
		f.write("CTO Summary:\n")
		f.write(cto_summary.strip() + "\n")
	print(Fore.GREEN + f"Report saved to {report_path}" + Style.RESET_ALL)

def format_agent_name(name: str) -> str:
	"""
	Return the agent's name in bold for console output.
	"""
	return Style.BRIGHT + name + Style.RESET_ALL

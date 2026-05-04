
from manager import orchestrate_incident
from utils import print_section_header, save_incident_report

def main():
    print_section_header("SYSTEM INITIALIZED")
    # Run the simulation and get the structured report
    result = orchestrate_incident(return_report=True)
    if result:
        # Extract data from the new dictionary format
        incident_type = result["incident"]["type"]
        cto_summary = result["cto_summary"]
        save_incident_report(incident_type, cto_summary)
        print("Simulation complete. Report saved to logs.")
    else:
        print("Simulation failed to return results.")


if __name__ == "__main__":
    main()

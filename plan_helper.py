#!/usr/bin/env python3
"""
Project Planning Helper Tool

A simple CLI tool to help create and manage project execution plans.
"""

import argparse
import datetime
from typing import List, Dict
import json

class ProjectPlan:
    """Represents a project execution plan."""
    
    def __init__(self, name: str, start_date: str = None, duration_weeks: int = 4):
        self.name = name
        self.start_date = start_date or datetime.date.today().isoformat()
        self.duration_weeks = duration_weeks
        self.phases = []
        self.risks = []
        self.milestones = []
    
    def add_phase(self, name: str, description: str, week: int):
        """Add a phase to the project plan."""
        self.phases.append({
            "name": name,
            "description": description,
            "week": week,
            "tasks": []
        })
    
    def add_task(self, phase_idx: int, task: str, owner: str = "TBD", days: int = 1):
        """Add a task to a specific phase."""
        if 0 <= phase_idx < len(self.phases):
            self.phases[phase_idx]["tasks"].append({
                "description": task,
                "owner": owner,
                "estimated_days": days,
                "completed": False
            })
    
    def add_risk(self, risk: str, impact: str, probability: str, mitigation: str):
        """Add a risk to the project plan."""
        self.risks.append({
            "risk": risk,
            "impact": impact,
            "probability": probability,
            "mitigation": mitigation
        })
    
    def add_milestone(self, name: str, description: str, date: str):
        """Add a milestone to the project plan."""
        self.milestones.append({
            "name": name,
            "description": description,
            "date": date,
            "completed": False
        })
    
    def calculate_dates(self):
        """Calculate dates for phases and tasks."""
        start = datetime.datetime.strptime(self.start_date, "%Y-%m-%d").date()
        dates = {}
        
        for i, phase in enumerate(self.phases):
            week = phase["week"]
            phase_start = start + datetime.timedelta(weeks=week - 1)
            phase_end = phase_start + datetime.timedelta(days=6)
            dates[i] = {
                "start": phase_start.isoformat(),
                "end": phase_end.isoformat()
            }
        
        return dates
    
    def to_markdown(self) -> str:
        """Generate a markdown representation of the plan."""
        md = f"# Project: {self.name}\n\n"
        
        # Executive Summary
        end_date = datetime.datetime.strptime(self.start_date, "%Y-%m-%d").date() + \
                   datetime.timedelta(weeks=self.duration_weeks)
        
        md += "## Executive Summary\n"
        md += f"- **Objective**: {self.name}\n"
        md += f"- **Timeline**: {self.start_date} to {end_date.isoformat()} ({self.duration_weeks} weeks)\n"
        md += "- **Status**: Planning\n\n"
        
        # Phases & Tasks
        md += "## Phases & Tasks\n\n"
        dates = self.calculate_dates()
        
        for i, phase in enumerate(self.phases):
            phase_dates = dates.get(i, {})
            md += f"### Phase {i+1}: {phase['name']}"
            if phase_dates:
                md += f" (Week {phase['week']})\n"
                md += f"**Timeline**: {phase_dates['start']} to {phase_dates['end']}\n"
            md += f"**Objective**: {phase['description']}\n\n"
            
            for task in phase["tasks"]:
                checkbox = "x" if task["completed"] else " "
                md += f"- [{checkbox}] {task['description']} "
                md += f"(Owner: {task['owner']}, Est: {task['estimated_days']}d)\n"
            md += "\n"
        
        # Risks
        if self.risks:
            md += "## Risks & Mitigations\n\n"
            md += "| Risk | Impact | Probability | Mitigation |\n"
            md += "|------|--------|-------------|------------|\n"
            for risk in self.risks:
                md += f"| {risk['risk']} | {risk['impact']} | {risk['probability']} | {risk['mitigation']} |\n"
            md += "\n"
        
        # Milestones
        if self.milestones:
            md += "## Milestones\n\n"
            for milestone in self.milestones:
                checkbox = "x" if milestone["completed"] else " "
                md += f"- [{checkbox}] **{milestone['name']}**: {milestone['description']} - {milestone['date']}\n"
            md += "\n"
        
        return md
    
    def to_dict(self) -> Dict:
        """Convert plan to dictionary for JSON export."""
        return {
            "name": self.name,
            "start_date": self.start_date,
            "duration_weeks": self.duration_weeks,
            "phases": self.phases,
            "risks": self.risks,
            "milestones": self.milestones
        }


def create_sample_plan():
    """Create a sample project plan."""
    plan = ProjectPlan("Sample Project", duration_weeks=4)
    
    # Phase 1
    plan.add_phase("Planning & Setup", "Initialize project and define requirements", 1)
    plan.add_task(0, "Define project goals and scope", "Product Owner", 2)
    plan.add_task(0, "Set up development environment", "Developer", 1)
    plan.add_task(0, "Create initial documentation", "Tech Lead", 2)
    
    # Phase 2
    plan.add_phase("Development - Core", "Build core functionality", 2)
    plan.add_task(1, "Implement main features", "Developer", 5)
    plan.add_task(1, "Write unit tests", "Developer", 2)
    
    # Phase 3
    plan.add_phase("Integration & Testing", "Integrate components and test", 3)
    plan.add_task(2, "Integration testing", "QA Engineer", 3)
    plan.add_task(2, "Bug fixes", "Developer", 2)
    
    # Phase 4
    plan.add_phase("Deployment & Launch", "Deploy to production", 4)
    plan.add_task(3, "Production deployment", "DevOps", 1)
    plan.add_task(3, "Smoke testing", "QA Engineer", 1)
    
    # Risks
    plan.add_risk("Technical complexity underestimated", "High", "Medium", 
                  "Add buffer time and technical spike sessions")
    plan.add_risk("Resource availability issues", "Medium", "Low",
                  "Cross-train team members and document well")
    
    # Milestones
    start = datetime.datetime.strptime(plan.start_date, "%Y-%m-%d").date()
    plan.add_milestone("M1", "Planning Complete", (start + datetime.timedelta(weeks=1)).isoformat())
    plan.add_milestone("M2", "Core Features Done", (start + datetime.timedelta(weeks=2)).isoformat())
    plan.add_milestone("M3", "Testing Complete", (start + datetime.timedelta(weeks=3)).isoformat())
    plan.add_milestone("M4", "Launch", (start + datetime.timedelta(weeks=4)).isoformat())
    
    return plan


def main():
    """Main CLI interface."""
    parser = argparse.ArgumentParser(
        description="Project Planning Helper Tool",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Generate a sample plan
  python plan_helper.py --sample

  # Create a new plan interactively
  python plan_helper.py --new "My Project" --weeks 6

  # Export plan to JSON
  python plan_helper.py --sample --output json
        """
    )
    
    parser.add_argument("--sample", action="store_true",
                       help="Generate a sample project plan")
    parser.add_argument("--new", type=str, metavar="NAME",
                       help="Create a new project plan with the given name")
    parser.add_argument("--weeks", type=int, default=4,
                       help="Duration in weeks (default: 4)")
    parser.add_argument("--output", choices=["markdown", "json"], default="markdown",
                       help="Output format (default: markdown)")
    parser.add_argument("--file", type=str,
                       help="Output file path (default: stdout)")
    
    args = parser.parse_args()
    
    plan = None
    
    if args.sample:
        plan = create_sample_plan()
    elif args.new:
        plan = ProjectPlan(args.new, duration_weeks=args.weeks)
        print(f"Created new plan: {args.new}")
        print(f"Duration: {args.weeks} weeks")
        print("\nUse the ProjectPlan API to add phases, tasks, risks, and milestones.")
        print("See the source code for examples.")
    else:
        parser.print_help()
        return
    
    if plan:
        if args.output == "markdown":
            output = plan.to_markdown()
        else:
            output = json.dumps(plan.to_dict(), indent=2)
        
        if args.file:
            with open(args.file, 'w') as f:
                f.write(output)
            print(f"Plan written to {args.file}")
        else:
            print(output)


if __name__ == "__main__":
    main()

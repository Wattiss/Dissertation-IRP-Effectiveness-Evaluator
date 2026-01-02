# Dissertation-IRP-Effectiveness-Evaluator
Incident Response Plan Effectiveness Evaluator for my Dissertation in MSc Computer Science (Cybersecurity) at Staffordshire University

A comprehensive desktop application for evaluating and testing Incident Response Plans (IRPs) through automated compliance analysis and interactive tabletop simulations.

## Overview

The IRP Evaluator is a PyQt5-based desktop application designed to help organizations assess the effectiveness of their Incident Response Plans. It provides both automated document analysis and interactive crisis simulation capabilities to ensure your IRP is comprehensive and actionable.

## Features

### 🔍 **Automated IRP Analysis**
- **Compliance Checking**: Automatically analyzes IRP documents against industry best practices
- **Keyword Analysis**: Identifies critical components like roles, phases, communication plans, and severity levels
- **Gap Identification**: Highlights missing elements and provides actionable recommendations
- **Scoring System**: Provides quantitative assessment of IRP completeness

### 🎯 **Interactive Tabletop Simulations**
- **Crisis Scenarios**: Pre-built realistic incident scenarios for testing decision-making
- **Custom Scenario Builder**: Create organization-specific crisis simulations
- **Decision Tracking**: Records and evaluates response decisions in real-time
- **Performance Scoring**: Measures team effectiveness during simulated incidents

### 📊 **Comprehensive Reporting**
- **Detailed Analysis Reports**: Comprehensive breakdown of IRP strengths and weaknesses
- **Simulation Results**: Performance metrics and decision analysis
- **Actionable Recommendations**: Prioritized improvement suggestions
- **PDF Export**: Professional report generation for stakeholders

### 🛠 **Additional Tools**
- **IRP Template Generator**: Creates industry-standard IRP templates
- **Session Management**: Save and load analysis sessions
- **Scenario Library**: Built-in crisis scenarios for immediate testing

## Installation

### Prerequisites
- Python 3.7 or higher
- Windows 10/11 (tested on Windows 10.0.26100)

### Quick Start
1. **Clone or download** this repository
2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```
3. **Run the application**:
   ```bash
   python desktop_evaluator.py
   ```

### Alternative: Use Executable
If you prefer not to install Python dependencies, use the provided executable:
```bash
./desktop_evaluator.exe
```

## Usage

### Getting Started
1. **Launch the application** - The main window opens with three tabs
2. **Load an IRP document** - Use the "Browse" button to select your IRP file (TXT format)
3. **Run analysis** - Click "Analyze IRP" to perform automated compliance checking
4. **Review results** - Examine the detailed analysis and recommendations

### Running Simulations
1. **Navigate to Simulation tab** - Switch to the second tab
2. **Select a scenario** - Choose from pre-built scenarios or create custom ones
3. **Start simulation** - Click "Start Simulation" to begin the crisis scenario
4. **Make decisions** - Respond to events and make critical decisions
5. **Review performance** - Analyze your decision-making effectiveness

### Generating Reports
1. **Complete analysis and/or simulation** - Ensure you have results to report on
2. **Navigate to Report tab** - Switch to the third tab
3. **Generate final report** - Click "Generate Final Report" for comprehensive assessment
4. **Export to PDF** - Use the export function for professional documentation

## File Structure

```
Dissertation App/
├── desktop_evaluator.py      # Main application source code
├── desktop_evaluator.exe     # Windows executable (37MB)
├── IRP.txt                   # Sample IRP document for testing
├── requirements.txt          # Python dependencies
└── README.md                 # This file
```

## Supported File Formats

- **Input**: Text files (.txt) containing IRP documents
- **Output**: HTML-formatted reports with PDF export capability

## Key Features Explained

### Compliance Checks
The application evaluates IRPs against four critical areas:
- **Roles and Responsibilities**: Ensures clear incident commander designation
- **IR Phases Coverage**: Validates all six NIST incident response phases
- **Communication Plan**: Checks for formal stakeholder communication protocols
- **Severity Levels**: Verifies incident classification and prioritization

### Simulation Engine
- **Event-driven scenarios**: Realistic crisis progression
- **Decision points**: Multiple-choice critical decisions
- **Scoring algorithm**: Evaluates decision quality and timing
- **Feedback system**: Provides immediate guidance on choices

## Troubleshooting

### Common Issues
- **Application won't start**: Ensure Python 3.7+ is installed and dependencies are satisfied
- **File loading errors**: Verify IRP files are in plain text format
- **Simulation issues**: Check that scenario files are properly formatted

### Performance
- **Large files**: The application handles IRP documents up to several MB efficiently
- **Memory usage**: Typical usage requires 50-100MB RAM
- **Processing time**: Analysis typically completes in 1-5 seconds

## Development

### Building from Source
1. Install development dependencies
2. Run with Python: `python desktop_evaluator.py`
3. For executable creation: Use PyInstaller or similar tool

### Architecture
- **Frontend**: PyQt5 for cross-platform GUI
- **Analysis Engine**: Custom keyword-based compliance checking
- **Simulation Engine**: Event-driven scenario processing
- **Reporting**: HTML-based report generation with PDF export

## Contributing

This is a dissertation project. For academic use, please ensure proper citation and attribution.

## License

This project is developed for academic research purposes. Please respect intellectual property rights and use responsibly.

## Support

For technical issues or questions about the application functionality, please refer to the code comments and documentation within the source files.

---

**Note**: This tool is designed for educational and organizational improvement purposes. Always consult with cybersecurity professionals when implementing or modifying actual incident response procedures.

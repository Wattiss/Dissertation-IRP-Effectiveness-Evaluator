import sys
import json
from datetime import datetime
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QPushButton, QTextEdit, QFileDialog, QLabel, QTabWidget,
    QGroupBox, QRadioButton, QStyle, QAction, QStatusBar,
    QProgressDialog, QInputDialog, QListWidget, QListWidgetItem,
    QMessageBox, QDialog
)
from PyQt5.QtGui import QFont
from PyQt5.QtCore import Qt
from PyQt5.QtPrintSupport import QPrinter

# --- Constants, Scenario, and Template Data ---
COMPLIANCE_CHECKS = {
    'roles': {'name': 'Roles and Responsibilities Defined', 'keywords': ['incident commander', 'security lead', 'communications lead'], 'required': 1, 'recommendation': "[High Priority] Your IRP lacks a clearly defined 'Incident Commander'. Designate a primary commander and a succession list to ensure clear decision-making authority during a crisis."},
    'phases': {'name': 'All IR Phases Covered', 'keywords': ['preparation', 'detection', 'analysis', 'containment', 'eradication', 'recovery'], 'required': 6, 'recommendation': "[High Priority] The IRP is missing one or more core phases of incident response (e.g., Preparation, Detection, etc.). Ensure all six phases are explicitly defined with associated procedures."},
    'communication': {'name': 'Formal Communication Plan', 'keywords': ['communication plan', 'stakeholder', 'media', 'regulators', 'law enforcement'], 'required': 2, 'recommendation': "[High Priority] Your IRP lacks a formal communication plan for key stakeholders (e.g., executives, legal, customers). Develop pre-approved templates and clear protocols."},
    'severity_levels': {'name': 'Incident Severity Levels Defined', 'keywords': ['severity', 'priority', 'high', 'medium', 'low', 'critical'], 'required': 4, 'recommendation': "[Medium Priority] Severity levels are mentioned but lack clear definitions. Define what constitutes a 'High', 'Medium', or 'Low' severity incident based on business impact to ensure proper prioritization."}
}

IRP_TEMPLATE_MARKDOWN = """
# Incident Response Plan (IRP) - [Your Company Name]

**Version:** 1.0
**Date:** {date}

---

## 1. Plan Overview and Objectives
This document outlines the procedures to detect, respond to, and recover from information security incidents. Our objectives are to:
- Minimize operational and financial impact.
- Protect confidential data and corporate reputation.
- Restore services in a timely manner.
- Meet legal and regulatory requirements.

## 2. Roles and Responsibilities
- **Incident Commander:** [Name/Role, e.g., CISO] - Overall authority during an incident.
- **Technical Lead:** [Name/Role, e.g., Lead Security Engineer] - Manages technical containment and eradication.
- **Communications Lead:** [Name/Role, e.g., Head of PR] - Manages all internal and external communication.
- **Legal Counsel:** [Name/Role] - Advises on legal and regulatory obligations.
- **Executive Sponsor:** [Name/Role, e.g., CTO/CEO] - Senior leadership contact.

## 3. Incident Response Phases (NIST SP 800-61)
### 3.1. Preparation
- Annual team training and tabletop exercises.
- Quarterly review of security tools and logging.
- Maintain secure, offline backups.

### 3.2. Detection & Analysis
- **Sources:** SIEM alerts, EDR alerts, user reports, etc.
- **Initial Analysis:** Triage the alert. The on-call analyst must validate the incident within 30 minutes.
- **Incident Severity Levels:**
    - **High:** Critical system outage, major data breach.
    - **Medium:** Service degradation, limited data exposure.
    - **Low:** Single-user issue, minor policy violation.

### 3.3. Containment
- Short-term: Isolate affected systems from the network.
- Long-term: Apply temporary firewall rules, disable compromised accounts.

### 3.4. Eradication
- Remove malware, close vulnerabilities.
- Re-image affected systems from a golden image.

### 3.5. Recovery
- Restore data from clean backups.
- Monitor systems for any signs of reinfection.
- Return systems to production.

### 3.6. Post-Incident Activity (Lessons Learned)
- A formal lessons-learned report must be completed within 14 days.

## 4. Communication Plan
- **Internal Stakeholders:** Use a pre-defined email template for executive updates.
- **External Stakeholders (Customers, Media):** All communication must be approved by the Communications Lead and Legal Counsel. Do not speculate.
- **Law Enforcement/Regulators:** Legal Counsel will manage all contact.

"""

# --- QSS (Qt Style Sheet) for a Bootstrap-like look ---
BOOTSTRAP_STYLE = """
/* Main Window and General Styling */
QMainWindow, QWidget, QDialog {
    background-color: #f8f9fa; /* Light gray background */
}

/* Tab Widget Styling */
QTabWidget::pane {
    border-top: 2px solid #dee2e6;
    background-color: #ffffff;
}

QTabBar::tab {
    background: #e9ecef;
    border: 1px solid #dee2e6;
    border-bottom: none;
    padding: 10px 20px;
    margin-right: 2px;
    border-top-left-radius: 4px;
    border-top-right-radius: 4px;
    color: #495057;
    font-weight: bold;
}

QTabBar::tab:selected {
    background: #ffffff;
    border-color: #dee2e6;
    border-bottom: 2px solid #ffffff; /* Cover the pane top border */
    color: #007bff;
}

QTabBar::tab:!selected:hover {
    background: #f1f3f5;
}

/* Button Styling */
QPushButton {
    border: 1px solid #007bff;
    border-radius: 4px;
    padding: 8px 16px;
    font-size: 14px;
    font-weight: bold;
    background-color: #007bff; /* Primary Blue */
    color: white;
}

QPushButton:hover {
    background-color: #0056b3;
    border-color: #0056b3;
}

QPushButton:pressed {
    background-color: #004085;
    border-color: #004085;
}

QPushButton:disabled {
    background-color: #c0c0c0;
    border-color: #a0a0a0;
}

/* Special button for secondary actions */
QPushButton#secondaryButton {
    background-color: #6c757d; /* Gray */
    border-color: #6c757d;
}
QPushButton#secondaryButton:hover {
    background-color: #5a6268;
    border-color: #545b62;
}
QPushButton#secondaryButton:pressed {
    background-color: #545b62;
    border-color: #545b62;
}

/* Text Edit and Labels */
QTextEdit, QListWidget {
    background-color: #ffffff;
    border: 1px solid #ced4da;
    border-radius: 4px;
    padding: 5px;
    font-size: 14px;
}

QTextEdit:focus, QListWidget:focus {
    border: 1px solid #80bdff; /* Highlight on focus */
}

QLabel {
    font-size: 14px;
    color: #212529;
}

QLabel#headerLabel {
    font-size: 24px;
    font-weight: bold;
    color: #343A40;
    padding-bottom: 10px;
}

/* GroupBox as a 'Card' */
QGroupBox {
    background-color: #f1f3f5;
    border: 1px solid #dee2e6;
    border-radius: 5px;
    margin-top: 10px;
    padding: 10px;
}

QGroupBox::title {
    subcontrol-origin: margin;
    subcontrol-position: top left;
    padding: 0 5px;
    left: 10px;
    color: #495057;
    font-weight: bold;
}

/* Radio Button Styling */
QRadioButton {
    spacing: 5px;
    font-size: 14px;
}

QRadioButton::indicator {
    width: 16px;
    height: 16px;
}

/* Menu and Status Bar */
QMenuBar {
    background-color: #e9ecef;
    font-size: 14px;
}
QStatusBar {
    background-color: #e9ecef;
    font-size: 12px;
}
"""

# --- Custom Scenario Dialog ---
class ScenarioBuilderDialog(QDialog):
    """A dialog for creating and editing custom simulation scenarios."""
    def __init__(self, parent=None, scenario=None):
        super().__init__(parent)
        self.setWindowTitle("Custom Scenario Builder")
        self.setMinimumSize(500, 400)
        self.layout = QVBoxLayout(self)
        
        self.list_widget = QListWidget()
        if scenario:
            self.load_scenario(scenario)
        self.layout.addWidget(self.list_widget)

        btn_layout = QHBoxLayout()
        add_event_btn = QPushButton("Add Event")
        add_decision_btn = QPushButton("Add Decision")
        remove_btn = QPushButton("Remove Selected")
        save_btn = QPushButton("Save & Close")
        save_btn.setObjectName("secondaryButton")

        add_event_btn.clicked.connect(self.add_event)
        add_decision_btn.clicked.connect(self.add_decision)
        remove_btn.clicked.connect(self.remove_item)
        save_btn.clicked.connect(self.accept)

        btn_layout.addWidget(add_event_btn)
        btn_layout.addWidget(add_decision_btn)
        btn_layout.addWidget(remove_btn)
        btn_layout.addStretch()
        btn_layout.addWidget(save_btn)
        self.layout.addLayout(btn_layout)
        
    def add_event(self):
        text, ok = QInputDialog.getText(self, "Add Event", "Enter event text (e.g., [INJECT]...):")
        if ok and text:
            item = QListWidgetItem(f"EVENT: {text}")
            item.setData(Qt.UserRole, {'type': 'event', 'text': text})
            self.list_widget.addItem(item)
            
    def add_decision(self):
        text, ok = QInputDialog.getText(self, "Add Decision", "Enter decision question:")
        if ok and text:
            options_str, ok = QInputDialog.getText(self, "Add Options", "Enter 2-4 options, separated by commas:")
            if ok and options_str:
                options = [opt.strip() for opt in options_str.split(',')]
                if not (2 <= len(options) <= 4):
                    QMessageBox.warning(self, "Invalid Options", "Please provide between 2 and 4 options.")
                    return
                correct_index, ok = QInputDialog.getInt(self, "Correct Option", "Enter correct option number (1-4):", 1, 1, len(options))
                if ok:
                    item = QListWidgetItem(f"DECISION: {text}")
                    item.setData(Qt.UserRole, {'type': 'decision', 'text': text, 'options': options, 'correct_index': correct_index - 1})
                    self.list_widget.addItem(item)
    
    def remove_item(self):
        for item in self.list_widget.selectedItems():
            self.list_widget.takeItem(self.list_widget.row(item))
            
    def get_scenario(self):
        return [self.list_widget.item(i).data(Qt.UserRole) for i in range(self.list_widget.count())]
    
    def load_scenario(self, scenario_data):
        for step in scenario_data:
            item_text = f"EVENT: {step['text']}" if step['type'] == 'event' else f"DECISION: {step['text']}"
            item = QListWidgetItem(item_text)
            item.setData(Qt.UserRole, step)
            self.list_widget.addItem(item)


# --- Main Application Class ---
class IRPEvaluatorApp(QMainWindow):
    """The main application window for the IRP Evaluator."""
    def __init__(self):
        super().__init__()
        self.setWindowTitle("IRP Effectiveness Evaluator")
        self.setMinimumSize(850, 700)
        
        self.state = {
            'irp_path': None, 'irp_text': '', 'compliance_results': {},
            'failed_checks': [], 'simulation_score': 'Not Completed',
            'custom_scenario': None
        }
        
        self.initUI()
        self.create_menu()
        self.create_status_bar()

    def initUI(self):
        """Initializes the main UI layout and components."""
        main_widget = QWidget()
        main_layout = QVBoxLayout(main_widget)
        main_layout.setContentsMargins(15, 15, 15, 15)
        main_layout.setSpacing(15)
        self.setCentralWidget(main_widget)
        
        header_label = QLabel("🛡️ IRP Effectiveness Evaluator")
        header_label.setObjectName("headerLabel")
        header_label.setAlignment(Qt.AlignCenter)
        main_layout.addWidget(header_label)

        self.tabs = QTabWidget()
        self.tabs.tabBar().setExpanding(True)
        main_layout.addWidget(self.tabs)

        self.create_analysis_tab()
        self.create_simulation_tab()
        self.create_report_tab()

    def create_menu(self):
        """Creates the main menu bar."""
        menu_bar = self.menuBar()
        file_menu = menu_bar.addMenu("&File")
        
        save_action = QAction("&Save Session...", self, triggered=self.save_session)
        load_action = QAction("&Load Session...", self, triggered=self.load_session)
        export_pdf_action = QAction("Export Report to &PDF...", self, triggered=self.export_report_to_pdf)
        exit_action = QAction("E&xit", self, triggered=self.close)

        file_menu.addAction(save_action)
        file_menu.addAction(load_action)
        file_menu.addSeparator()
        file_menu.addAction(export_pdf_action)
        file_menu.addSeparator()
        file_menu.addAction(exit_action)
        
        tools_menu = menu_bar.addMenu("&Tools")
        generate_template_action = QAction("Generate IRP &Template...", self, triggered=self.generate_irp_template)
        tools_menu.addAction(generate_template_action)

    def create_status_bar(self):
        """Creates the bottom status bar."""
        self.status_bar = QStatusBar()
        self.setStatusBar(self.status_bar)
        self.status_bar.showMessage("Ready. Please load an IRP file to begin.")

    def create_analysis_tab(self):
        """Creates the UI for the Document Analysis tab."""
        self.analysis_tab = QWidget()
        layout = QVBoxLayout(self.analysis_tab)
        layout.setSpacing(10)
        layout.setContentsMargins(20, 20, 20, 20)

        file_layout = QHBoxLayout()
        self.file_label = QLabel("No IRP file selected.")
        self.file_label.setWordWrap(True)
        
        browse_button = QPushButton("Browse for IRP File...")
        browse_button.setIcon(self.style().standardIcon(QStyle.SP_DirOpenIcon))
        browse_button.setObjectName("secondaryButton")
        browse_button.clicked.connect(self.browse_file)
        
        file_layout.addWidget(self.file_label)
        file_layout.addStretch()
        file_layout.addWidget(browse_button)
        layout.addLayout(file_layout)

        self.analyze_button = QPushButton("Analyze IRP Document")
        self.analyze_button.setEnabled(False)
        self.analyze_button.clicked.connect(self.run_analysis)
        layout.addWidget(self.analyze_button)
        
        self.analysis_results_text = QTextEdit()
        self.analysis_results_text.setLineWrapMode(QTextEdit.WidgetWidth)
        self.analysis_results_text.setReadOnly(True)
        layout.addWidget(self.analysis_results_text)
        
        self.tabs.addTab(self.analysis_tab, "1. Document Analysis")


    def create_report_tab(self):
        """Creates the UI for the Final Report tab."""
        self.report_tab = QWidget()
        layout = QVBoxLayout(self.report_tab)
        layout.setSpacing(10)
        layout.setContentsMargins(20, 20, 20, 20)

        generate_report_button = QPushButton("Generate Final Report")
        layout.addWidget(generate_report_button)

        self.report_output_text = QTextEdit()
        self.report_output_text.setLineWrapMode(QTextEdit.WidgetWidth)
        self.report_output_text.setReadOnly(True)
        layout.addWidget(self.report_output_text)

        generate_report_button.clicked.connect(self.generate_final_report)
        self.tabs.addTab(self.report_tab, "3. Final Report")

    # --- Backend Logic and Feature Methods ---

    def browse_file(self):
        path, _ = QFileDialog.getOpenFileName(self, "Open IRP File", "", "Text Files (*.txt)")
        if path:
            self.state['irp_path'] = path
            self.file_label.setText(f"<b>Selected:</b> ...{path[-40:]}")
            self.analyze_button.setEnabled(True)
            self.status_bar.showMessage(f"Loaded IRP file: {path}", 5000)

    def run_analysis(self):
        if not self.state.get('irp_path'): return
        try:
            with open(self.state['irp_path'], 'r', encoding='utf-8') as f:
                self.state['irp_text'] = f.read().lower()
            
            report_text = "<h3>IRP Document Analysis Results</h3><hr>"
            self.state['failed_checks'] = []
            self.state['compliance_results'] = {}
            
            for check_key, check_data in COMPLIANCE_CHECKS.items():
                found_keywords = [kw for kw in check_data['keywords'] if kw in self.state['irp_text']]
                score = len(found_keywords)
                if score >= check_data['required']:
                    status = "<font color='#28a745'><b>✅ PASSED</b></font>"
                    self.state['compliance_results'][check_key] = True
                else:
                    status = "<font color='#dc3545'><b>❌ FAILED</b></font>"
                    self.state['compliance_results'][check_key] = False
                    self.state['failed_checks'].append(check_key)
                report_text += f"<p><b>{check_data['name']}:</b> {status} (Found {score}/{check_data['required']} keywords)</p>"
            
            self.analysis_results_text.setHtml(report_text)
            self.tabs.setCurrentIndex(0)
            self.status_bar.showMessage("IRP analysis complete.", 3000)
        except Exception as e:
            QMessageBox.critical(self, "File Error", f"Error processing file: {e}")

    def generate_irp_template(self):
        path, _ = QFileDialog.getSaveFileName(self, "Save IRP Template", "IRP_Template.md", "Markdown Files (*.md);;Text Files (*.txt)")
        if path:
            try:
                with open(path, 'w', encoding='utf-8') as f:
                    f.write(IRP_TEMPLATE_MARKDOWN.format(date=datetime.now().strftime("%Y-%m-%d")))
                self.status_bar.showMessage("IRP template saved successfully.", 5000)
                QMessageBox.information(self, "Success", f"IRP template saved to:\n{path}")
            except Exception as e:
                QMessageBox.critical(self, "Error", f"Could not save template: {e}")

    def build_custom_scenario(self):
        dialog = ScenarioBuilderDialog(self, self.state.get('custom_scenario'))
        if dialog.exec_() == QDialog.Accepted:
            self.state['custom_scenario'] = dialog.get_scenario()
            if self.state['custom_scenario']:
                self.scenario_label.setText("<b>Scenario:</b> Custom")
                self.status_bar.showMessage("Custom scenario loaded.", 5000)
            else:
                self.scenario_label.setText("<b>Scenario:</b> Default Ransomware")
                self.state['custom_scenario'] = None

    def save_session(self):
        path, _ = QFileDialog.getSaveFileName(self, "Save Session", "irp_evaluation.json", "JSON Files (*.json)")
        if path:
            try:
                with open(path, 'w', encoding='utf-8') as f:
                    json.dump(self.state, f, indent=4)
                self.status_bar.showMessage(f"Session saved to {path}", 5000)
            except Exception as e:
                QMessageBox.critical(self, "Error", f"Could not save session: {e}")

    def load_session(self):
        path, _ = QFileDialog.getOpenFileName(self, "Load Session", "", "JSON Files (*.json)")
        if path:
            try:
                with open(path, 'r', encoding='utf-8') as f:
                    self.state = json.load(f)
                self.refresh_ui_from_state()
                self.status_bar.showMessage(f"Session loaded from {path}", 5000)
            except Exception as e:
                QMessageBox.critical(self, "Error", f"Could not load session: {e}")

    def refresh_ui_from_state(self):
        """Updates the entire UI based on the current self.state dictionary."""
        if self.state.get('irp_path'):
            self.file_label.setText(f"<b>Selected:</b> ...{self.state['irp_path'][-40:]}")
            self.analyze_button.setEnabled(True)
            self.run_analysis()
        else:
            self.file_label.setText("No IRP file selected.")
            self.analyze_button.setEnabled(False)
            self.analysis_results_text.clear()

        self.scenario_label.setText("<b>Scenario:</b> Custom" if self.state.get('custom_scenario') else "<b>Scenario:</b> Default Ransomware")
        self.simulation_log.clear()
        self.generate_final_report()

    def export_report_to_pdf(self):
        if not self.report_output_text.toPlainText().strip():
            QMessageBox.warning(self, "Warning", "Please generate a report first before exporting.")
            return
            
        path, _ = QFileDialog.getSaveFileName(self, "Export PDF", "IRP_Effectiveness_Report.pdf", "PDF Files (*.pdf)")
        if path:
            printer = QPrinter(QPrinter.HighResolution)
            printer.setOutputFormat(QPrinter.PdfFormat)
            printer.setOutputFileName(path)
            
            progress = QProgressDialog("Generating PDF...", "Cancel", 0, 0, self)
            progress.setWindowModality(Qt.WindowModal)
            progress.show()
            
            self.report_output_text.document().print_(printer)
            
            progress.close()
            self.status_bar.showMessage(f"Report exported to {path}", 5000)

    def start_simulation(self):
        self.current_scenario = self.state.get('custom_scenario') or DEFAULT_SCENARIO
        if not self.current_scenario:
            QMessageBox.warning(self, "No Scenario", "No scenario is loaded. Please build a custom one or restart the app.")
            return

        self.state.update({'simulation_step': 0, 'correct_decisions': 0, 'total_decisions': 0})
        self.simulation_log.clear()
        self.start_sim_button.setEnabled(False)
        self.submit_decision_button.setEnabled(False)
        self.advance_simulation()

    def advance_simulation(self):
        step_index = self.state['simulation_step']
        if step_index >= len(self.current_scenario):
            self.simulation_log.append("<h3>--- Simulation Complete ---</h3>")
            self.decision_box.setVisible(False)
            self.submit_decision_button.setVisible(False)
            self.submit_decision_button.setEnabled(True)
            self.start_sim_button.setEnabled(True)
            total = self.state['total_decisions']
            correct = self.state['correct_decisions']
            self.state['simulation_score'] = (correct / total) * 100 if total > 0 else 0
            self.status_bar.showMessage(f"Simulation complete. Score: {self.state['simulation_score']:.1f}%", 5000)
            return

        current_step = self.current_scenario[step_index]
        if current_step['type'] == 'event':
            self.simulation_log.append(f"<p><i>{current_step['text']}</i></p><hr>")
            self.state['simulation_step'] += 1
            self.advance_simulation()
        elif current_step['type'] == 'decision':
            self.decision_box.setTitle(current_step['text'])
            for i, option_text in enumerate(current_step['options']):
                self.radio_buttons[i].setText(option_text)
                self.radio_buttons[i].setVisible(True)
                self.radio_buttons[i].setAutoExclusive(False)
                self.radio_buttons[i].setChecked(False)
                self.radio_buttons[i].setAutoExclusive(True)
            for i in range(len(current_step['options']), 4):
                 self.radio_buttons[i].setVisible(False)
            self.decision_box.setVisible(True)
            self.submit_decision_button.setVisible(True)
            self.submit_decision_button.setEnabled(True)

    def process_decision(self):
        self.submit_decision_button.setEnabled(False)
        step_index = self.state['simulation_step']
        decision_data = self.current_scenario[step_index]
        selected_index = -1
        for i, rb in enumerate(self.radio_buttons):
            if rb.isChecked(): selected_index = i; break
        if selected_index == -1: 
            self.submit_decision_button.setEnabled(True)
            return

        self.state['total_decisions'] += 1
        if selected_index == decision_data['correct_index']:
            self.state['correct_decisions'] += 1
            feedback = f"<p><font color='#28a745'><b>✅ Correct!</b></font></p><hr>"
        else:
            feedback = f"<p><font color='#dc3545'><b>❌ Incorrect.</b> The better choice was '{decision_data['options'][decision_data['correct_index']]}'.</font></p><hr>"
        
        self.simulation_log.append(f"<p><b>Your Choice:</b> {decision_data['options'][selected_index]}</p>{feedback}")
        self.decision_box.setVisible(False)
        self.submit_decision_button.setVisible(False)
        self.state['simulation_step'] += 1
        self.advance_simulation()

    def generate_final_report(self):
        if 'compliance_results' not in self.state or not self.state['compliance_results']:
            self.report_output_text.setHtml("<h3>Please analyze an IRP document first on Tab 1.</h3>")
            return

        passed_count = sum(1 for result in self.state['compliance_results'].values() if result)
        total_count = len(self.state['compliance_results'])
        compliance_score = (passed_count / total_count) * 100 if total_count > 0 else 0
        
        report = f"<h2>Final Effectiveness Report</h2><hr>"
        report += f"<h3>1. Document Compliance Score: <b>{compliance_score:.1f}%</b></h3>"
        report += f"<i>(Based on keyword analysis. {passed_count}/{total_count} checks passed.)</i>"
        
        sim_score = self.state.get('simulation_score', 'Not Completed')
        if isinstance(sim_score, float):
            report += f"<h3>2. Tabletop Simulation Score: <b>{sim_score:.1f}%</b></h3>"
            report += "<i>(Measures decision-making effectiveness during a simulated crisis.)</i>"
            overall_score = (compliance_score * 0.4) + (sim_score * 0.6)
            report += f"<hr><h2>Overall Resilience Score: <font size='+2' color='#007bff'><b>{overall_score:.1f} / 100</b></font></h2><hr>"
        else:
            report += f"<h3>2. Tabletop Simulation Score: <b>{sim_score}</b></h3>"
        
        report += "<h3>3. Actionable Recommendations</h3><ul>"
        if not self.state.get('failed_checks', []):
            report += "<li><font color='#28a745'>✅ All compliance checks passed. Review IRP for clarity and add specific playbooks.</font></li>"
        else:
            for check_key in self.state['failed_checks']:
                report += f"<li>{COMPLIANCE_CHECKS[check_key]['recommendation']}</li>"
        
        if isinstance(sim_score, float) and sim_score < 80:
             report += "<li>[Medium Priority] The simulation revealed hesitation or incorrect actions. Conduct regular tabletop exercises with the entire IR team.</li>"
        report += "</ul>"
        
        self.report_output_text.setHtml(report)
        self.tabs.setCurrentIndex(2)
        self.status_bar.showMessage("Final report generated.", 3000)


# --- Application Entry Point ---
if __name__ == '__main__':
    app = QApplication(sys.argv)
    app.setFont(QFont('Segoe UI', 10))
    app.setStyleSheet(BOOTSTRAP_STYLE)
    
    main_win = IRPEvaluatorApp()
    main_win.show()
    sys.exit(app.exec_())
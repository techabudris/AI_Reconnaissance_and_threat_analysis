import subprocess
import os
import sys
import joblib
from datetime import datetime
from fpdf import FPDF
from rich.console import Console
from rich.table import Table
from rich.progress import Progress
from plyer import notification

console = Console()

class SecurityReport(FPDF):
    def header(self):
        self.set_font('Helvetica', 'B', 15)
        self.cell(0, 10, 'AI Reconnaissance & Threat Analysis Report', align='C', new_x="LMARGIN", new_y="NEXT")
        self.ln(10)

def trigger_alert(filename, risk_label, confidence):
    if "HIGH" in risk_label and confidence > 0.8:
        notification.notify(
            title="⚠️ CRITICAL THREAT DETECTED",
            message=f"High risk identified in {filename} ({confidence*100:.1f}%)",
            app_name="AI Recon Suite",
            timeout=10
        )

def main():
    if len(sys.argv) < 2:
        console.print("[red]Usage: python3 master_control.py <target>[/red]")
        sys.exit()

    target = sys.argv[1]
    # Static directory name as requested
    output_dir = f"result/{target}"
    
    # Create directory before running recon
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
    
    console.print(f"[bold blue][*] Initializing AI Suite for Target: {target}[/bold blue]")

    # 1. Run Recon (The Senses) - Passing output_dir to Bash
    with Progress() as progress:
        task = progress.add_task("[cyan]Executing Recon Scripts...", total=100)
        subprocess.run(["bash", "recon.sh", target, output_dir])
        progress.update(task, completed=100)

    # 2. Load AI Brain
    try:
        model = joblib.load('security_model.pkl')
    except FileNotFoundError:
        console.print("[bold red]Error: security_model.pkl not found. Run 'python3 train_model.py' first![/bold red]")
        sys.exit()

    # 3. Setup Reporting
    table = Table(title=f"AI Analysis Dashboard: {target}")
    table.add_column("Source File", style="magenta")
    table.add_column("AI Prediction", style="yellow")
    table.add_column("Confidence", style="green")

    pdf = SecurityReport()
    pdf.add_page()
    pdf.set_font("Helvetica", size=12)
    pdf.cell(0, 10, text=f"Target: {target} | Date: {datetime.now().date()}", new_x="LMARGIN", new_y="NEXT")
    pdf.ln(10)

    terminal_risk_map = {0: "🟢 LOW", 1: "🟠 MEDIUM", 2: "🔴 HIGH"}
    pdf_risk_map = {0: "LOW", 1: "MEDIUM", 2: "HIGH"}

    # 4. Processing & Real-Time Alerting
    files_found = 0
    for root, dirs, files in os.walk(output_dir):
        for file in files:
            if file.endswith(".txt"):
                files_found += 1
                path = os.path.join(root, file)
                try:
                    with open(path, 'r', errors='ignore') as f:
                        content = f.read()
                except:
                    continue
                
                if content.strip():
                    pred_idx = model.predict([content.lower()])[0]
                    prob = model.predict_proba([content.lower()]).max()
                    
                    risk_t = terminal_risk_map[pred_idx]
                    risk_p = pdf_risk_map[pred_idx]
                    
                    table.add_row(file, risk_t, f"{prob*100:.1f}%")
                    trigger_alert(file, risk_t, prob)
                    
                    pdf.set_font("Helvetica", 'B', 11)
                    pdf.cell(0, 10, text=f"Log Source: {file}", new_x="LMARGIN", new_y="NEXT")
                    pdf.set_font("Helvetica", size=10)
                    pdf.multi_cell(0, 5, text=f"Risk: {risk_p} | Confidence: {prob*100:.1f}%\n")
                    pdf.ln(2)

    if files_found == 0:
        console.print("[yellow][!] No analysis files found in the result directory.[/yellow]")
    else:
        console.print(table)
    
    # 5. Finalize PDF Report
    report_path = f"{output_dir}/Final_Report.pdf"
    try:
        pdf.output(report_path)
        console.print(f"\n[bold green][+] Analysis Complete. PDF generated at: {report_path}[/bold green]")
    except Exception as e:
        console.print(f"[red]Failed to save PDF: {e}[/red]")

if __name__ == "__main__":
    main()

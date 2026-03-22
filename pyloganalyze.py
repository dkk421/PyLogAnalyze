from textual.app import App, ComposeResult
from textual.widgets import Header, Footer, DataTable
from textual.containers import Container
import argparse

class LogViewer(App):

    def __init__(self, log_path: str) -> None:
        super().__init__()
        self.log_path = log_path

    def compose(self) -> ComposeResult:
        yield Header()
        yield Container(DataTable())
        yield Footer()

    def on_mount(self) -> None:
        table = self.query_one(DataTable)
        table.add_columns("Timestamp", "Message")

        try:
            with open(self.log_path, 'r', encoding='utf-8', errors='ignore') as f:
                for line in f:
                    line = line.rstrip('\n')
                    if not line:
                        continue
                    timestamp = line[:19] if len(line) >= 19 else line
                    message = line[19:] if len(line) > 19 else ""
                    table.add_row(timestamp, message)
        except Exception as e:
            table.add_row("Error", str(e))

def main():
    parser = argparse.ArgumentParser(description="PyLogAnalyze - TUI log viewer")
    parser.add_argument("logfile", help="Path to log file")
    args = parser.parse_args()

    app = LogViewer(args.logfile)
    app.run()


if __name__ == "__main__":
    main()
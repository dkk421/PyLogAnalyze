from textual.app import App, ComposeResult
from textual.widgets import Header, Footer, DataTable, Input, Button
from textual.containers import Container
from textual.containers import Container, HorizontalGroup
import argparse

class LogViewer(App):

    def __init__(self, log_path: str) -> None:
        super().__init__()
        self.log_path = log_path
        self.filter_pattern = None

    def compose(self) -> ComposeResult:
        yield Header()
        yield HorizontalGroup(

            Input(placeholder="Введите regexp для фильтрации (например, ERROR)"),
            Button("Применить", variant="primary")
        )
        yield Container(DataTable())
        yield Footer()

    def on_mount(self) -> None:
        table = self.query_one(DataTable)
        table.add_columns("Timestamp", "Message")

        try:
            with open(self.log_path, 'r', encoding='cp1251', errors='ignore') as f:
                # Открываем debug.txt для записи
                with open('debug.txt', 'w', encoding='utf-8') as debug:
                    for line in f:
                        line = line.rstrip('\n')
                        if not line:
                            continue
                        timestamp = line[:23] if len(line) >= 23 else line
                        message = line[23:].lstrip() if len(line) > 23 else ""
                        table.add_row(timestamp, message)
                        # Записываем в debug-файл каждую строку
                        debug.write(f"Timestamp: {timestamp}\nMessage: {message}\n\n")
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
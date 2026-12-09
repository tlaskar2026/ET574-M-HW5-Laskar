
import wx
from data_analysis import PhishingDataAnalyzer


class PhishingAnalyzerGUI(wx.Frame):

    def __init__(self):
        super().__init__(
            parent=None,
            title="Phishing Website Analyzer",
            size=(550, 400)
        )

        self.analyzer = PhishingDataAnalyzer()

        panel = wx.Panel(self)
        layout = wx.BoxSizer(wx.VERTICAL)

        title = wx.StaticText(
            panel,
            label="Phishing Website Analyzer"
        )

        title_font = title.GetFont()
        title_font.PointSize += 5
        title_font = title_font.Bold()
        title.SetFont(title_font)

        description = wx.StaticText(
            panel,
            label="Analyze legitimate and phishing websites"
        )

        self.results = wx.TextCtrl(
            panel,
            style=wx.TE_MULTILINE | wx.TE_READONLY
        )

        analyze_button = wx.Button(
            panel,
            label="Analyze Dataset and Show Graph"
        )

        analyze_button.Bind(
            wx.EVT_BUTTON,
            self.analyze_dataset
        )

        layout.Add(title, 0, wx.ALL | wx.CENTER, 15)
        layout.Add(description, 0, wx.ALL | wx.CENTER, 10)
        layout.Add(self.results, 1, wx.EXPAND | wx.ALL, 15)
        layout.Add(analyze_button, 0, wx.ALL | wx.CENTER, 15)

        panel.SetSizer(layout)

        self.Centre()

    def analyze_dataset(self, event):

        self.analyzer.load_data()

        results = self.analyzer.analyze_data()

        if results is None:
            self.results.SetValue(
                "Unable to load the dataset. Check dataset.csv."
            )
            return

        output = "Website Analysis Results\n\n"

        for website, count in results.items():
            output += f"{website}: {count}\n"

        self.results.SetValue(output)

        self.analyzer.plot_data()


if __name__ == "__main__":

    app = wx.App()

    window = PhishingAnalyzerGUI()

    window.Show()

    app.MainLoop()

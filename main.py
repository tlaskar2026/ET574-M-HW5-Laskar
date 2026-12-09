import wx
from gui import PhishingAnalyzerGUI

if __name__ == "__main__":
    app = wx.App()
    window = PhishingAnalyzerGUI()
    window.Show()
    app.MainLoop()
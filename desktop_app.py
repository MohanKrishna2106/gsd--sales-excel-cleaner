import os
import sys
import webview

# Enable native Save As download dialogs inside the Windows WebView2 window
webview.settings["ALLOW_DOWNLOADS"] = True


def resource_path(filename):
  base = getattr(sys, "_MEIPASS", os.path.dirname(os.path.abspath(__file__)))
  return os.path.join(base, filename)


if __name__ == "__main__":
  html_file = resource_path("index.html")
  webview.create_window(
      title="Sales Excel Cleaner & Standardization Studio",
      url=f"file:///{html_file.replace(os.sep, '/')}",
      width=1360,
      height=880,
      min_size=(1024, 700),
      text_select=True,
  )
  webview.start()

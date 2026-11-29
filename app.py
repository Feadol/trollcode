import webview

webview.settings["ALLOW_DOWNLOADS"] = True
webview.create_window("Troll Code", "https://trollcode.shipstatic.com/", width=1100, height=750, background_color="#000000")
webview.start(private_mode=False)

Set WshShell = CreateObject("WScript.Shell")
WshShell.CurrentDirectory = "D:\bharat-job"
WshShell.Run "python auto_engine.py", 0, False
Set WshShell = Nothing

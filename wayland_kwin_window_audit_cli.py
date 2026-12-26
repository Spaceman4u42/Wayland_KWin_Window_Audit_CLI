def main():
 import os,json
 print(json.dumps(dict(tool='Wayland_KWin_Window_Audit_CLI',load=os.getloadavg())))
if __name__=="__main__": main()

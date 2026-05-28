print("FLAPPY BIRD installer script")


while True:
    x=input("[1] = install via browser\n[2] = install dependencies\n[3] = git install\n[4] = other options (experimental)\n[0] = quit\n$> ")
    if x == "1":
        try:
            import webbrowser
            webbrowser.open("https://github.com/rickastley10/flappy-bird-on-python")
            print("the download started")
            print("-- ! install completed ! --")
        except:
            print("-- ! install failed ! --")
            print("-- ! error occured ! --")
    elif x=="2":
        x=input("what os are you using?\n[1] = windows\n[2] = linux\n[3] = macos\n[4] = other\n[0] = back\n$> ")
        try:
            import os
            if x=="1":
                os.system("python -m pip install tk")
                os.system("python -m pip install tkinter")
                os.system("python3 -m pip install tk")
                os.system("python3 -m pip install tkinter")
                os.system("pip install tk")
                os.system("pip install tkinter")
                os.system("pip3 install tk")
                os.system("pip3 install tkinter")
                print("-- ! install completed ! --")
            elif x=="2":
                x=input("what do you want to use?\n[1] = apt\n[2] = dnf\n[3] = pacman\n[4] = pip\n[0] = back\n$> ")
                if x=="1":
                    os.system("sudo apt install tk")
                    print("-- ! install completed ! --")
                elif x=="2":
                    os.system("sudo dnf install tk")
                    print("-- ! install completed ! --")
                elif x=="3":
                    os.system("sudo pacman -Sy tk")
                    print("-- ! install completed ! --")
                elif x=="4":
                    os.system("python -m pip install tk")
                    os.system("python -m pip install tkinter")
                    os.system("python3 -m pip install tk")
                    os.system("python3 -m pip install tkinter")
                    os.system("pip install tk")
                    os.system("pip install tkinter")
                    os.system("pip3 install tk")
                    os.system("pip3 install tkinter")
                    print("-- ! install completed ! --")
                else:
                    pass

            elif x=="3" or x=="4":
                os.system("python -m pip install tk")
                os.system("python -m pip install tkinter")
                os.system("python3 -m pip install tk")
                os.system("python3 -m pip install tkinter")
                os.system("pip install tk")
                os.system("pip install tkinter")
                os.system("pip3 install tk")
                os.system("pip3 install tkinter")
                print("-- ! install completed ! --")
            else:
                pass
        except:
            print("-- ! install failed ! --")
            print("-- ! error occured ! --")

    elif x=="3":
        try:
            import os
            os.system("git clone https://github.com/rickastley10/flappy-bird-on-python.git")
            print("-- ! install completed ! --")
        except:
            print("-- ! install failed ! --")
            print("-- ! error occured ! --")
    elif x=="4":
        x=input("=> !WARNING! <=\n- EXPERIMENTAL ONLY -\n[1] = install without assets\n[2] = open github in a webbrowser\n[3] = clear everything\n[4] = cmd\n[0] = back\n $>")
        if x=="1":
            try:
                open("flappy.py", "w").write()
                print("-- ! install completed ! --")
            except:
                print("-- ! install failed ! --")
                print("-- ! error occured ! --")
        elif x=="2":
            try:
                import webbrowser
                webbrowser.open("https://github.com/rickastley10/flappy-bird-on-python/archive/refs/heads/main.zip")
                print("-- ! install completed ! --")
            except:
                print("-- ! install failed ! --")
                print("-- ! error occured ! --")

        elif x=="3":
            x=input("[1] = bash / zsh\n[2] = cmd\n[3] = other\n[0] = back\n$> ")
            if x=="1":
                try:
                    import os
                    os.system("clear")
                except:
                    print("-- ! error occured ! --")
            elif x=="2":
                try:
                    import os
                    os.system("cls")
                except:
                    print("-- ! error occured ! --")
            elif x=="3":
                try:
                    import os
                    os.system("clear")
                    os.system("cls")
                except:
                    print("-- ! error occured ! --")
            else:
                pass
        elif x=="4":
            try:
                import os
                while True:
                    x=input("type [exit] to exit\n$> ")
                    if x!="exit" and x!="quit":
                        os.system(x)
                    else:
                        break

            except:
                print("-- ! error occured ! --")
                    
    
    else:
        quit()
from jsonrpcclient import request, parse
import requests

def makeFolder():
    print("what is the servers port?")
    portToCall = int(input())
    print("enter the name of the folder you want to create:")
    name = input()
    try:
        response = requests.post(f"http://localhost:{portToCall}/", json=request("make_folder", params={"folderName": name}))
        parsed = parse(response.json())
        print(parsed.result)
    except:
        print("----- Are you sure that port and function exist?")

def deleteFolder():
    print("what is the servers port?")
    portToCall = int(input())
    print("enter the name of the folder you want to delete:")
    name = input()
    try:
        response = requests.post(f"http://localhost:{portToCall}/", json=request("delete_folder", params={"folderName": name}))
        parsed = parse(response.json())
        print(parsed.result)
    except:
        print("----- Are you sure that port and function exist?")

def whoAreYou():
    print("what is the servers port?")
    portToCall = int(input())
    try:
        response = requests.post(f"http://localhost:{portToCall}/", json=request("whoareyou"))
        parsed = parse(response.json())
        print(parsed.result)
    except:
        print("----- Are you sure that port and function exist?")

def sendPing():
    # send a request to the server
    print("what is the servers port?")
    portToCall = int(input())

    try:
        response = requests.post(f"http://localhost:{portToCall}/", json=request("ping"))
        parsed = parse(response.json())
    
        print(parsed.result)
    except:
        print(" ----- Are you sure that port and function exist?")

def getVersion():
     # send a request to the server
    print("what is the servers port?")
    portToCall = int(input())

    try:
        response = requests.post(f"http://localhost:{portToCall}/", json=request("get_version"))
        parsed = parse(response.json())
    
        print(parsed.result)
    except:
        print(" ----- Are you sure that port and function exist?")

def search():
    # send a request to the server
    print("what is the servers port?")
    portToCall = int(input())
    print("what is the name of the file you are trying to find?:")
    fileName = input()

    try:
        response = requests.post(f"http://localhost:{portToCall}/", json=request("search", params={"fileName": fileName}))
        parsed = parse(response.json())
    
        print(parsed.result)
    except:
        print(" ----- Are you sure that port and function exist?")

def startup():
    # send a request to the server
    print("what is the servers port?")
    portToCall = int(input())
    print("what number of the server you are trying to start?:")
    serverNumber = input()

    try:
        response = requests.post(f"http://localhost:{portToCall}/", json=request("startup", params={"serverNumber": serverNumber}))
        parsed = parse(response.json())
    
        print(parsed.result)
    except:
        print(" ----- Are you sure that port and function exist?")

def online():
    # send a request to the server
    print("what is the servers port?")
    portToCall = int(input())
    print("Please enter the server number that is online:")
    serverNumber = input()

    try:
        response = requests.post(f"http://localhost:{portToCall}/", json=request("online", params={"serverNumber": serverNumber}))
        parsed = parse(response.json())
    
        print(parsed.result)
    except:
        print(" ----- Are you sure that port and function exist?")

def shutdown():
    print("what is the servers port?")
    portToCall = int(input())
    print("enter server number to shut down:")
    serverNumber = input()
    try:
        response = requests.post(f"http://localhost:{portToCall}/", json=request("shutdown", params={"serverNumber": serverNumber}))
        parsed = parse(response.json())
        print(parsed.result)
    except:
        print("----- Are you sure that port and function exist?")
    
def listFriends():
    print("what is the servers port?")
    portToCall = int(input())
    try:
        response = requests.post(f"http://localhost:{portToCall}/", json=request("list_friends"))
        parsed = parse(response.json())
        print(parsed.result)
    except:
        print("----- Are you sure that port and function exist?")

def heartbeat():
    print("what is the servers port?")
    portToCall = int(input())
    try:
        response = requests.post(f"http://localhost:{portToCall}/", json=request("heartbeat"))
        parsed = parse(response.json())
        print(parsed.result)
    except:
        print("----- Are you sure that port and function exist?")

def passMsg():
    print("what is the servers port?")
    portToCall = int(input())
    print("enter your message:")
    msg = input()
    print("enter target server number:")
    serverNum = input()
    try:
        response = requests.post(f"http://localhost:{portToCall}/", json=request("passMsg", params={"msg": msg, "serverNum": serverNum}))
        parsed = parse(response.json())
        print(parsed.result)
    except:
        print("----- Are you sure that port and function exist?")
    


print("Welcome!")
while True:
    print("please type a menu option")
    print("1. make a folder")
    print("2. delete a folder")
    print("3. whoareyou")
    print("4. get python version")
    print("5. ping")
    print("6. Search for a file")
    print("7. Startup a new server.")
    print("8. Notify online!")
    print("9. shutdown")
    print("10. list friends")
    print("11. heartbeat")
    print("12. pass message")

    option = int(input())
    if option == 1:
        makeFolder()
    elif option == 2:
        deleteFolder()
    elif option == 3:
        whoAreYou()
    elif option == 4:
        getVersion()
    elif option == 5:
        sendPing()
    elif option == 6:
        search()
    elif option == 7:
        startup()
    elif option == 8:
        online()
    elif option == 9:
        shutdown()
    elif option == 10:
        listFriends()
    elif option == 11:
        heartbeat()
    elif option == 12:
        passMsg()

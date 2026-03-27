from jsonrpcserver import Success, method, serve
from jsonrpcclient import request, parse
import sys
import os
import subprocess
import requests
if len(sys.argv) > 1:
    serverNumber = sys.argv[1]
else:
    print("sorry you forgot to add a server number... shutting down")
    quit()

portNumber = int("500" + serverNumber)

friendsList = []

#whoareyou method
#prints the server number and port when requested by client
@method
def whoareyou():
    return Success(f"I am server {serverNumber} on port {portNumber}")

#make_folder method
#creates a directory with the chosen name by client when requested
@method
def make_folder(folderName):
    os.makedirs(folderName, exist_ok=True)
    return Success(f"Folder '{folderName}' created successfully.")

#delete_folder method
#delets a directory when requested
@method
def delete_folder(folderName):
    if os.path.isdir(folderName):
        os.rmdir(folderName)
        return Success(f"Folder '{folderName}' deleted successfully.")
    else:
        return Success(f"Folder '{folderName}' doesn't exist.")
    
#get version method
# this gets the curent version of python running
@method
def get_version():
    return Success(sys.version)

#search method
# this method searchs for a file in the current directory and lets client know if it's existing or not
@method
def search(fileName):
    if os.path.exists(fileName):
        return Success(f"File: {fileName} was found successfully.")
    return Success(f"File: {fileName} not found.")
    
@method
def ping():
    return Success("pong")

#startup method
# this method starts a new server on chosen port number by client
@method 
def startup(serverNumber):
    subprocess.Popen(["python", "s.py", str(serverNumber)])
    return Success(f"Server: {serverNumber} started on port 500{serverNumber} ")

#online method
# this method notifys other servers that the server is online and adds it to friendlist array
@method
def online(serverNumber):
    port = int("500" + str(serverNumber))
    if port not in friendsList:
        friendsList.append(port)
    return Success(f"Port: {port} is online and added to list of friends.")

#shutdown method
# this method sends a message to server that is running on port to shutdown
@method
def shutdown(serverNumber):
    port = int("500" + str(serverNumber))
    if port in friendsList:
        friendsList.remove(port)
    return Success(f"Port: {port} is shut down.")

#listfriends method
# this method returns list of port numbers it knows servres are running on
@method
def list_friends():
    return Success(f"List of friends: {friendsList}")

#heartbeat method
# pings all running servers
@method
def heartbeat():
    for friend in friendsList:
        try:
            response = requests.post(f"http://localhost:{friend}/",json=request("ping"))
            parsed = parse(response.json())
            print(f"{friend} : {parsed.result}")
        except:
            print(f"{friend} is not receiving ping.")
    return Success("Heartbeat successfull")

@method
def passMsg(msg, serverNum):
    if serverNumber == str(serverNum):
        return Success(f"Server: {serverNumber} has received the message: '{msg}' successfully.")
    for friend in friendsList:
        try:
            response = requests.post(f"http://localhost:{friend}/", json=request("passMsg", params={"msg": msg, "serverNum": serverNum}))
            parsed = parse(response.json())
            return Success(parsed.result)
        except:
            print(f"could not reach {friend}")
    return Success(f"couldnt send message to server {serverNum}")

if __name__ == "__main__":
        print(f"server number {serverNumber} running.....")
        serve(port=portNumber)

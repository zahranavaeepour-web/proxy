import datetime
import json
import requests
class Client:
    def __init__(self,ip) :
        self.ip = ip


class Server:
    def __init__(self,ip):
        self.ip = ip
    def processing(self,req):
        try :
            response = requests.get(req)
            return response.status_code
        except Exception as e :
            return e

def log_proxy(server,client,req):
    log_time = str(datetime.datetime.now())
    result =str( server.processing(req))
    info ={
        "Date_Time" : log_time ,
        "Server_IP" : server.ip ,
        "Client" : client.ip ,
        "Result_code" :  result ,

    }
    with open("log.json","at+") as file :
        file.write(json.dumps(info))
        file.write("\n")


if __name__ == "__main__":
    server1 = Server("1.4.2.7")
    client1 = Client("192.168.2.1")
    req = "http://google.com"
    log_proxy(server1,client1,req)
from socket import *
import os

serverPort = 6394

serverSocket = socket(AF_INET, SOCK_STREAM)
serverSocket.bind(('', serverPort))
serverSocket.listen(1)

print("Web Server is running on port", serverPort)

totalRequests = 0
successRequests = 0
failedRequests = 0

while True:
    connectionSocket, addr = serverSocket.accept()

    request = connectionSocket.recv(1024).decode()

    totalRequests += 1

    try:
        firstLine = request.split("\n")[0]
        method = firstLine.split()[0]
        path = firstLine.split()[1]

        if method != "GET":
            status = "400 Bad Request"
            responseBody = "<h1>400 Bad Request</h1>"
            failedRequests += 1

        else:
            if path == "/" or path == "/index.html" or path == "/home_en.html" or path == "/en":
                filePath = "html/home_en.html"

            elif path == "/ar" or path == "/home_ar.html":
                filePath = "html/home_ar.html"

            elif path.startswith("/css/"):
                filePath = path[1:]

            elif path.startswith("/imgs/"):
                filePath = path[1:]

            else:
                filePath = "html" + path

            if os.path.exists(filePath):
                status = "200 OK"

                file = open(filePath, "rb")
                content = file.read()
                file.close()

                header = "HTTP/1.1 " + status + "\r\n\r\n"

                connectionSocket.send(header.encode() + content)

                successRequests += 1

                print("Client:", addr)
                print("Requested:", path)
                print("Status:", status)
                print("Total requests:", totalRequests)
                print("Successful requests:", successRequests)
                print("Failed requests:", failedRequests)
                print("-------------------------")

                connectionSocket.close()
                continue

            else:
                status = "404 Not Found"
                responseBody = "<h1>Requested file not found</h1>"
                failedRequests += 1

    except:
        status = "400 Bad Request"
        responseBody = "<h1>400 Bad Request</h1>"
        failedRequests += 1
        path = "Malformed Request"

    header = "HTTP/1.1 " + status + "\r\n"
    header += "Content-Type: text/html\r\n\r\n"

    connectionSocket.send(header.encode() + responseBody.encode())

    print("Client:", addr)
    print("Requested:", path)
    print("Status:", status)
    print("Total requests:", totalRequests)
    print("Successful requests:", successRequests)
    print("Failed requests:", failedRequests)
    print("-------------------------")

    connectionSocket.close()
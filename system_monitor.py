import time
import datetime
import psutil
import json
import os
import platform
import socket

file="logs.json"
logs={}
if not os.path.exists(file):
    with open(file,"w")as f:
        json.dump({},f)
else:
    with open(file,"r")as f:
        logs=json.load(f)
def clear():
    os.system("cls" if os.name == "nt" else "clear")

def gettime():
    return datetime.datetime.today().strftime("%Y-%m-%d  %H:%M:%S")
def ghz(x):
    return round(x/1024,2)
def convertToGb(f):
    return round((f/1024**3),2)
def showSystemInfo():
    print("\n----------System Information----------\n")
    print(f"OS Name : {platform.system()}")
    print(f"OS Version : {platform.release()}")
    print(f"Architecture : {platform.architecture()[0]}")
    print(f"Machine Type : {platform.machine()}")
    print(f"Hostname : {socket.gethostname()}")
    print(f"Processor : {platform.processor()}")
    print(f"Logged-In User: {os.getlogin()}")
    print("\n---------------------------------------\n")

def showRamInfo():
    print("\n----------RAM Information----------\n")
    print(f"Total RAM: {convertToGb(psutil.virtual_memory()[0])} GB")
    print(f"Used RAM: {convertToGb(psutil.virtual_memory()[3])} GB")
    print(f"Available RAM : {convertToGb(psutil.virtual_memory()[1])} GB")
    print(f"RAM Usage % : {round(psutil.virtual_memory()[2])}%")
    print("\n------------------------------------\n")
def showCpuInfo():
    print("\n----------CPU Information----------\n")
    print(f"Physical Cores : {psutil.cpu_count(logical=False)}")
    print(f"Logical Cores : {psutil.cpu_count(logical=True)}")
    print(f"Cpu Frequency : {(ghz(psutil.cpu_freq()[0]))} GHz")
    print("\n------------------------------------\n")
def monitorCpu(n):
    try:
        while True:
            print(f"\rCPU% : {psutil.cpu_percent()}\t|\tCPU Frequency :  {ghz(psutil.cpu_freq()[0])} GHz",end="")
            time.sleep(n)
    except KeyboardInterrupt:
        print("\nExited Successfully.")
def showDisks(x):
    if x==1:
        for i in psutil.disk_partitions():
            print(f"Disk {i[0][0:1]}",end="\t|\t")
    elif x==0:
        for i in psutil.disk_partitions():
            print(f"{i[0]}")
    else:
        for i in psutil.disk_partitions():
            print(f"{i[0][0:1]} : {i[2]}")
def showDiskInfo():
    print("\n----------Disk Information----------\n")
    print(f"All Drives : ",end="")
    showDisks(1)
    print()
    print(f"Mount Points : ")
    showDisks(0)
    print(f"File System Type : ")
    showDisks(3)
def showDiskUsage():
    print("\n----------Disk Usage----------\n")
    for i in psutil.disk_partitions():

        print(f"Drive {i[0][0:1]} : ")
        print(f"Total Disk Space : {convertToGb(psutil.disk_usage(i[0])[0])} GB")
        print(f"Used Disk Space : {convertToGb(psutil.disk_usage(i[0])[1])} GB")
        print(f"Free Disk Space : {convertToGb(psutil.disk_usage(i[0])[2])} GB")
        print(f"Disk Usage % : {psutil.disk_usage(i[0])[3]} %")
        print("\n----------------------------\n")

def get_cpuinfo():
    psutil.cpu_percent()
    time.sleep(0.1)
    cpu=(psutil.cpu_percent(),psutil.cpu_freq()[0])
    return cpu
def get_raminfo():
    ram=(psutil.virtual_memory()[0],psutil.virtual_memory()[1],psutil.virtual_memory()[2])
    return ram
def get_diskinfo():
    disk={}
    for i in psutil.disk_partitions():
        disk[i[0]]=psutil.disk_usage(i[0])
    return disk
def logger(cpuinfo,raminfo,diskinfo):
    log={}
    time=gettime()
    cpu=cpuinfo
    ram=raminfo
    disk=diskinfo
    log[time]={"Cpu" : {"Utilization":f"{cpu[0]}%","Frequency" : f"{ghz(cpu[1])} GHz"},"Ram": {"Total Memory":f"{convertToGb(ram[0])} GB","Available Memory":f"{convertToGb(ram[1])} GB","Utilization":f"{ram[2]}%"},"Disk" : {}}
    for disks,values in disk.items():
        log[time]["Disk"][disks[0:1]]={"Total Space":f"{convertToGb(values[0])} GB", "Free Space":f"{convertToGb(values[2])} GB","Utilization":f"{values[3]}%"}
    return log
def saveLogs():
    logs.update(logger(get_cpuinfo(),get_raminfo(),get_diskinfo()))
    with open(file,"w")as f:
        json.dump(logs,f,indent=4)
def viewlogs():
    for timestamps in logs:
        print(f"Timestamp : {timestamps}")
        for components in logs[timestamps]:
            print("---------------------------")
            print()
            print(f"System Component : {components}")
            print()
            for key,variables in logs[timestamps][components].items():
                print(f"{key} : {variables}")
def main():
    print("================================================")
    print("               System Monitor v1.0              ")
    print("================================================")
    while True:
        ch=int(input("1. View System Information\n2. CPU Monitoring\n3. RAM Information\n4. Disk Information\n5. Take Log Snapshot\n6. View Logs\n7. Clear Screen\n8. Exit\n"))
        if ch==1:
            showSystemInfo()
        elif ch==2:
            n=float(input("Enter the time interval between the monitors in second(s):\n"))
            print("Starting Cpu Monitoring... ")
            print("Press 'Ctrl + C' to exit")
            monitorCpu(n)
        elif ch==3:
            showRamInfo()
        elif ch==4:
            showDiskInfo()
            showDiskUsage()
        elif ch==5:
            print("Taking System Snapshot...")
            saveLogs()
            print("Snapshot Saved Succesfully ✔")
            print(f"Timestamp : {gettime()}")
        elif ch==6:
            viewlogs()
        elif ch==7:
            clear()
        elif ch==8:
            break
        else:
            print("Invalid Input!")
main()

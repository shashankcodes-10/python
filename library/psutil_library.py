import psutil

def check_cpu():
    cpu_usage = psutil.cpu_percent(interval=1)
    cpu_threhold = int(input("enter the threshold value for cpu : "))

    if cpu_usage > cpu_threhold:
        print("cpu is overloading,check the consumption")

    else:
        print(f"cpu consumption is : {cpu_usage}")
check_cpu()        

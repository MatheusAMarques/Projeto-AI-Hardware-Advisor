import psutil
import platform


def gb(valor):
    return valor / (1024 ** 3)


def obter_cpu():

    uso = psutil.cpu_percent(interval=0.2)

    frequencia = psutil.cpu_freq()

    if frequencia:
        frequencia_ghz = frequencia.current / 1000
    else:
        frequencia_ghz = 0

    return {
        "modelo": platform.processor(),
        "uso": uso,
        "frequencia": frequencia_ghz,
        "nucleos": psutil.cpu_count(logical=False),
        "threads": psutil.cpu_count(logical=True)
    }


def obter_ram():

    memoria = psutil.virtual_memory()

    return {
        "total": gb(memoria.total),
        "usada": gb(memoria.used),
        "disponivel": gb(memoria.available),
        "uso": memoria.percent
    }


def obter_disco():

    # Em Windows use "C:\\"; em Linux/Mac use "/"
    caminho = "C:\\" if platform.system() == "Windows" else "/"

    disco = psutil.disk_usage(caminho)

    return {
        "total": gb(disco.total),
        "usado": gb(disco.used),
        "livre": gb(disco.free),
        "uso": disco.percent
    }


def obter_gpu():

    # Nesta primeira versão vamos deixar
    # a GPU para implementar separadamente.

    return {
        "modelo": "Intel Iris Xe / GPU",
        "uso": None,
        "temperatura": None
    }


def obter_temperaturas():

    # Temperaturas serão adicionadas
    # através do LibreHardwareMonitor.

    return {
        "cpu": None,
        "gpu": None,
        "ssd": None
    }


def obter_hardware():

    return {
        "cpu": obter_cpu(),
        "ram": obter_ram(),
        "disco": obter_disco(),
        "gpu": obter_gpu(),
        "temperatura": obter_temperaturas()
    }

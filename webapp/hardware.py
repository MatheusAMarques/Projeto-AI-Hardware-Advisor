import psutil
import platform
import winreg  # Biblioteca nativa do Windows
import wmi
import pythoncom

def gb(valor):
    return valor / (1024 ** 3)

# implemento de nome amigavel--
def obter_nome_cpu_amigavel():
    nome_bruto = ""
    
    # 1. Puxa o nome real do processador direto do Windows
    if platform.system() == "Windows":
        try:
            chave = winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE, r"HARDWARE\DESCRIPTION\System\CentralProcessor\0")
            nome_bruto, _ = winreg.QueryValueEx(chave, "ProcessorNameString")
            winreg.CloseKey(chave)
        except Exception:
            nome_bruto = platform.processor()
    else:
        nome_bruto = platform.processor()

    # 2. Filtra os termos técnicos para deixar o nome limpo
    # Exemplo de entrada: "13th Gen Intel(R) Core(TM) i7-13700K @ 3.40GHz"
    nome_limpo = nome_bruto.replace("(R)", "").replace("(TM)", "")
    nome_limpo = nome_limpo.split("@")[0]  # Remove a parte da frequência final
    nome_limpo = nome_limpo.replace("CPU", "").replace("Processor", "").strip()
    
    # Resultado final: "13th Gen Intel Core i7-13700K" ou "AMD Ryzen 7 5800X"
    return nome_limpo


def obter_cpu():

    uso = psutil.cpu_percent(interval=0.2)

    frequencia = psutil.cpu_freq()

    if frequencia:
        frequencia_ghz = frequencia.current / 1000
    else:
        frequencia_ghz = 0

    return {
        "modelo": obter_nome_cpu_amigavel(),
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
    modelo = "Desconhecida"
    uso = None

    pythoncom.CoInitialize()
    try:
        w = wmi.WMI()
        gpus = w.Win32_VideoController()
        if gpus:
            modelo = gpus[0].Name
    except Exception:
        pass

    try:
        w2 = wmi.WMI(namespace="root\\CIMV2")
        engines = w2.Win32_PerfFormattedData_GPUPerformanceCounters_GPUEngine()
        total = sum(int(e.UtilizationPercentage) for e in engines)
        uso = min(total, 100)
    except Exception:
        uso = None

    return {
        "modelo": modelo,
        "uso": uso,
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


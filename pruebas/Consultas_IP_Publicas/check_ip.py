import requests
import sys

def consultar_ip(ip):
    try:
        # Usamos la API de ip-api que es gratuita y no requiere registro
        url = f"http://ip-api.com/json/{ip}"
        response = requests.get(url).json()
        
        if response.get("status") == "success":
            print("\n" + "="*30)
            print(f"RESULTADOS PARA: {ip}")
            print("="*30)
            print(f"País:      {response.get('country')} ({response.get('countryCode')})")
            print(f"Estado:    {response.get('regionName')}")
            print(f"Ciudad:    {response.get('city')}")
            print(f"ISP:       {response.get('isp')}")
            print(f"Org:       {response.get('org')}")
            print(f"AS:        {response.get('as')}")
            print("="*30)
        else:
            print(f"\nError: No se pudo encontrar información para la IP {ip}")
            
    except Exception as e:
        print(f"Error de conexión: {e}")

if __name__ == "__main__":
    if len(sys.argv) > 1:
        consultar_ip(sys.argv[1])
    else:
        print("No se proporcionó ninguna IP.")
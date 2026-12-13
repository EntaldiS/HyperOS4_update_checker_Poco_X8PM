# #скриптец для мониторинга выхода hyper os 4 на телефон poco x8 pro max
from datetime import datetime
import winsound
import requests
from bs4 import BeautifulSoup


def time_stamp(is_monitoring):  # логирование на перезапись последней проверки
    with open('checkUpdate.txt', 'w', encoding='utf-8') as file:
        now = datetime.now()
        string_format = now.strftime('%Y-%m-%d %H:%M:%S')  # обычный лог проверки
        if not is_monitoring:  # обновление доступно, больше не мониторим
            file.write(f"{string_format}\n===ОБНОВЛЕНИЕ ДОСТУПНО!===")
        else:
            file.write(f"{string_format}\n")


def notification():  # издает звуковой сигнал
    for three_times in range(1, 4):  # 3 раза проиграет звуковой сигнал
        for i in range(1, 10):
            winsound.Beep(i * 100, 200)
    input()  # для обратной связи с юзером


def get_all_cells(url):  # вырезает из html dom текстовые ячейки из таблицы
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36'}
    try:
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()
    except requests.RequestException as err_msg:
        print(f'Ошибка при подключении к сайту {err_msg}')
        return None

    dom = BeautifulSoup(response.text, "html5lib")
    tbody = dom.find('tbody')
    if not tbody:
        print('Таблица на сайте не найдена!')
        return None

    global_table_cells = tbody.find_all('td')
    if len(global_table_cells) < 3: #если менее 3х ячеек, то ошибка
        print('Спарсилось меньше 3х ячеек таблицы!')
        return None
    else:
        return global_table_cells


def check_update(global_table_cells, old_version, is_monitoring):  # сверяет данные ячеек с меня интересующими
    if global_table_cells[1].string == 'Not yet' and old_version.casefold() in global_table_cells[2].string.casefold():
        print("Обновления НЕТ\n")
        return is_monitoring
    else:
        print("Обновление ПРИЛЕТЕЛО!!!")
        is_monitoring = False
        return is_monitoring  # нужен для дальнейшего выхода из функции в мейне


def main():
    url = 'https://xiaomifirmware.com/firmware/dash/#xf-global'
    old_version = 'OS3.0.304.0.WPLMIXM'
    is_monitoring = True

    table_cells = get_all_cells(url)

    if table_cells is None:  # проверка списка. если были ошибки в его формировании, то он будет None
        return

    is_monitoring = check_update(table_cells, old_version, is_monitoring)

    if not is_monitoring:  # если обновление прилетело, играем звук и пишем лог
        notification()
        time_stamp(is_monitoring)
        return

    time_stamp(is_monitoring)  # если нет то обычная временная метка

if __name__ == "__main__":
    main()

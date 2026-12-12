# #скриптец для мониторинга выхода hyper os 4 на телефон poco x8 pro max
from datetime import datetime
import winsound
import requests
import time
from bs4 import BeautifulSoup

def time_stamp (is_monitoring):   #логирование на перезапись последней проверки
	with open ('checkUpdate.txt', 'w') as file:
		now = datetime.now ()
		string_format = now.strftime ('%Y-%m-%d %H:%M:%S')
		if is_monitoring == False: #обновление доступно, больше не мониторим
			file.write (f"{string_format}\n===ОБНОВЛЕНИЕ ДОСТУПНО!===")
		else:
			file.write(f"{string_format}\n")

def notification():      #издает звуковой сигнал
	for three_times in range (1, 4): # 3 раза проиграет звуковой сигнал
		for i in range(1, 10):
			winsound.Beep(i * 100, 200)
	input () #для обратной связи с юзером

def get_all_cells (url): #вырезает из html dom текстовые ячейки из таблицы
	response = requests.get (url)
	dom = BeautifulSoup (response.text, "html5lib")
	global_table_cells = dom.find ('tbody').find_all ('td')
	return global_table_cells

def check_update (global_table_cells, old_version, isMonitoring): #сверяет данные ячеек с меня интересующими
	if global_table_cells[1].string == 'Not yet' and old_version.casefold () in global_table_cells[2].string.casefold ():
		print (f"Обновления НЕТ\n")
		return isMonitoring
	else:
		print ("Обновление ПРИЛЕТЕЛО!!!")
		isMonitoring = False
		return isMonitoring #нужен для дальнейшего выхода из функции в мейне

def main ():
	url = 'https://xiaomifirmware.com/firmware/dash/#xf-global'
	old_version = 'OS3.0.304.0.WPLMIXM'
	isMonitoring = True

	isMonitoring = check_update(get_all_cells(url), old_version, isMonitoring)

	if isMonitoring == False: #если обновление прилетело, играем звук и пишем лог
		notification()
		time_stamp(isMonitoring)
		return

	time_stamp(isMonitoring) #если нет то обычная временная метка

if __name__ == "__main__":
	main()

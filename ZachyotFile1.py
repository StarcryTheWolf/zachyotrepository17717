with open('hbb.fa', 'r') as file:
    Raw_HBB_NameIs = file.read().splitlines() #сотворение массива строк
Raw_HBB = ''.join(Raw_HBB_NameIs[1:]).replace('\n', '').replace('\r', '').upper()
#удаление первой строки в join lines, затем происходит склейка всего в одну строку дял удобства работы

with open('codon_table.txt', 'r') as file:
    Codon_Table = {} #создание словаря кодонов из файла таблицы кодонов
    for line in file:
        line = line.strip() #для удаления лишних символов
        if not line:
            continue #для возвращения к началу цикла, если строка пустая
        code, protein = line.split() #делит кодировку и белок
        Codon_Table[code.upper()] = protein #установка соответствия между кодом и белком. плюс аппер на случай, если там строчные буквы в фаста файле

ManulReady = "" #задаёт пустую строку, куда запишется итоговый результат
for i in range(0, len(Raw_HBB) - 2, 3): #создаёт трёхбуквенный отрывок из Raw_HBB, чтобы считать его и игнорирует лишние буквы в конце, чтобы на три делилось
#0 начало, лен-2 - стоп, 3 это шаг. то есть эта двойка - это "лишние" от лен, которые отрубаются при их наличии
    Codon = Raw_HBB[i:i+3] #берёт кусок от и до и+3 не включительно
    ProteinReady = Codon_Table[Codon] #это переменная для записи туда белков
    if ProteinReady == '*':
        break #это для стоп-кодонов
    ManulReady += ProteinReady

print(ManulReady)

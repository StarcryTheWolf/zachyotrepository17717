with open('manul.vcf', 'r') as file:
    TheManulFile = file.read().splitlines()
TheManulFile = [item.split('\t', -1) for item in TheManulFile] #разделение строк в читабельный вид
TheManulFile = TheManulFile[3:] #удаление заголовков
TheManulQualifiedLines = [] #создание пустого массива для записи биаллельных линий
for line in TheManulFile:
    if len(line[3]) == 1:
        if len(line[4]) == 1: #проверка биаллельности
            QUAL = line[5]
            if QUAL == ".":
                QUAL = 0 #для того, чтобы метод инт заработал, тк там нужно число, а 0 все равно не подходит по условию
            else:
                QUAL = int(line[5])
            if QUAL >= 31: #для условия QUAL > 30
                TheManulQualifiedLines.append(line)
TransverseManulLines = 0 #создание переменной кол-ва подходящих по трансверий линий
TransiteManulLines = 0 #создание аналогичной переменной для транзиций
NumberOfQualifiedLines = len(TheManulQualifiedLines) #для подсчёта процентов

TransverseCodes = ['AA', 'AG', 'TT', 'TC', 'GG','GA', 'CC', 'CT']
TransiteCodes = ['AC', 'TG', 'GT', 'CA']
#для сравнения нужны конкретные коды и они заданы выше
LineNumber = 0 #для пронумеровывания линий

for line in TheManulQualifiedLines:
    LineCheck = line[3] + line[4]
    for item in TransverseCodes:
        if item == LineCheck:
            TransverseManulLines += 1
    for item in TransiteCodes:
        if item == LineCheck:
            TransiteManulLines += 1
            #подсчёт трансверсных и транзитных линий
    LineNumber += 1
    Heterozygote_Array = []
    Heterozygote_Array.append(line[9])
    Heterozygote_Array.append(line[10])
    Heterozygote_Array.append(line[11])
    Heterozygote_Array.append(line[12])
    Heterozygote_Array.append(line[13])
    Heterozygote_Array.append(line[14])  # очень эффективный способ сборки всего в один массив
    Heterozygote_all_num = len(Heterozygote_Array)
    Heterozygote_temp_num = 0
    for line in Heterozygote_Array:
        if line == "0/1":
            Heterozygote_temp_num += 1
        if line == "1/0":
            Heterozygote_temp_num += 1
    Heterozygote_Answer = round(Heterozygote_temp_num / Heterozygote_all_num, 2)
    print("Доля гетерозигот в записи номер ", LineNumber, " равна ", Heterozygote_Answer)

Answer1 = (TransverseManulLines/NumberOfQualifiedLines)
Answer2 = (TransiteManulLines/NumberOfQualifiedLines)
print("Доля транзиций:", round(Answer1, 2))
print("Доля трансляций:", round(Answer2, 2))


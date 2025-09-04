assignment = 0
title1 = "FLOWCHART"
title2 = "HASIL FLOWCHART ( 1 - 14 )"
mode = 0

def flowChart():
    print()
    print("                                         ( my_var )")
    print("                                             ||  ----> Apakah bernilai ganjil / genap?")
    print("                                             ||")
    print("                 GANJIL                      ||                     GENAP")
    print("                   ====================================================")
    print("                   ||---> Jika dipangkatkan 3 apakah sama dengan 27? ||  ------> Apakah bernilai lebih dari atau sama dengan 10?")
    print("                   ||                                                ||")
    print("         TIDAK     ||         YA                           YA        ||        TIDAK")
    print("         =======================                           =======================")
    print("         ||                    ||                          ||                    ||")
    print("( my_var ditambah 4 ) ( my_var dibagi 1,5 )        ( my_var dikali 2 ) ( my_var dikurangi 2 )")
    print("  # Assignment 1         # Assignment 2              # Assignment 3      # Assignment 4")
    print()

def title(x):
    for i in range(20 - int(len(x) / 2)):
        print("/", end='')
    print(x, end='')
    for i in range(20 - int(len(x) / 2)):
        print("/", end='')
    print()

def line():
    for i in range(40):
        print("/", end='')
    print()

def cekAssignment(x):
    match x:
        case 1:
            print("Assignment 1")
        case 2:
            print("Assignment 2")
        case 3:
            print("Assignment 3")
        case 4:
            print("Assignment 4")

def statement(x):
    if x % 2:
        if x ** 3 != 27:
            x += 4
            assignment = 1
        else:
            x /= 1.5
            assignment = 2
    else:
        if x <= 10:
            x *= 2
            assignment = 3
        else:
            x -= 2
            assignment = 4
    print( int(x), end='     ||   ')
    cekAssignment(assignment)

title(title1)

flowChart()

title(title2)

print("my_var hasil     jenis assignment")
for i in range(1, 15):
    my_var = i
    print(" ",i, " || ", end='')
    statement(my_var)

line()

while 1:
    print()
    my_var = input("Masukkan nilai my_var :")
    print("Hasil  ||   Jenis Assignment")
    statement( int(my_var))
    line()
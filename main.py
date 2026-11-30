import persegi
import persegi_panjang
import segitiga
import lingkaran


while True:
    print("\n================================")
    print("       GEOMETRY CALCULATOR")
    print("================================")
    print("1. Persegi")
    print("2. Persegi Panjang")
    print("3. Segitiga")
    print("4. Lingkaran")
    print("0. Keluar")
    print("================================")

    pilihan = input("Pilihan: ")

    if pilihan == "1":
        sisi = float(input("Masukkan sisi: "))

        hasil_luas = persegi.luas(sisi)
        hasil_keliling = persegi.keliling(sisi)

        print("Luas     :", round(hasil_luas, 2))
        print("Keliling :", round(hasil_keliling, 2))

    elif pilihan == "2":
        panjang = float(input("Masukkan panjang: "))
        lebar = float(input("Masukkan lebar: "))

        hasil_luas = persegi_panjang.luas(
            panjang, lebar
        )

        hasil_keliling = persegi_panjang.keliling(
            panjang, lebar
        )

        print("Luas     :", round(hasil_luas, 2))
        print("Keliling :", round(hasil_keliling, 2))

    elif pilihan == "3":
        alas = float(input("Masukkan alas: "))
        tinggi = float(input("Masukkan tinggi: "))
        b = float(input("Masukkan sisi kedua: "))
        c = float(input("Masukkan sisi ketiga: "))

        hasil_luas = segitiga.luas(alas, tinggi)
        hasil_keliling = segitiga.keliling(alas, b, c)

        print("Luas     :", round(hasil_luas, 2))
        print("Keliling :", round(hasil_keliling, 2))

    elif pilihan == "4":
        r = float(input("Masukkan jari-jari: "))

        hasil_luas = lingkaran.luas(r)
        hasil_keliling = lingkaran.keliling(r)

        print("Luas     :", round(hasil_luas, 2))
        print("Keliling :", round(hasil_keliling, 2))

    elif pilihan == "0":
        print("Program selesai.")
        break

    else:
        print("Pilihan tidak valid.")
       

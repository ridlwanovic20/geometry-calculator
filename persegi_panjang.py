def luas(panjang, lebar):
    return panjang * lebar

def keliling(panjang, lebar):
    return 2 * (panjang + lebar)

if __name__ == "__main__":
    panjang = float(input("Masukkan panjang: "))
    lebar = float(input("Masukkan lebar: "))

    print(f"Luas persegi panjang: {luas(panjang, lebar)}")
    print(f"Keliling persegi panjang: {keliling(panjang, lebar)}")
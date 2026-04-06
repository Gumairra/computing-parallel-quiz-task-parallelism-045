# taks parallelims, Menyiapakan makanaan
import threading
import time

def mie():
    print("Masak Mie...")
    time.sleep(2)
    print("Mie siap!")

def telur():
    print("Masak Telur...")
    time.sleep(3)
    print("Telur siap!")

def minuman():
    print("Bikin Minuman...")
    time.sleep(1)
    print("\nMinuman siap!")

if __name__ == "__main__":
    threads = []
    print("Menyiapkan makanan dimulai")

    for task in [mie, telur, minuman]:
        t = threading.Thread(target=task)
        threads.append(t)
        t.start()

    for t in threads:
        t.join()

   
    print("Semua makanan siap disajikan")

    # selesai dengan berbeda-beda waktu, karena terdapat time.sleep() yang berbeda.
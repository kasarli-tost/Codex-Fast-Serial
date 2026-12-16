import serial
import time
import json

# Codex Project Pyserial-Basic Lib 2.0
baglanti_sema = """
0x05 //bağlanma istek
0x06 //kabül
0x15 //red
0x90 //Auto Ayar Gönderimi
0x91 //Auto Ayar Gönderimi desteklerim diyor
"""
baglanti_sema = ""

ser = None
debug = False
global ayar
ayar = ""

def ayarlar(port,baud,timeout,mode):
    global ayar
    global ser
    if mode == 0:
        try:
            ser = serial.Serial(port=port, baudrate=baud, timeout=timeout)
            ser.flush()
            time.sleep(2)
            print("Codex Serial:Bağlantı Kuruldu!")
        except serial.serialutil.SerialException as hata_kodu1:
            print(
                f"Upss! Codex Serial Arduinoya Bağlanamadı Şu Anki Ayarlanmış port:{port} | Ham Hata Kodu:{hata_kodu1}")
            exit()
    if mode == 1:
        try:
            ser = serial.Serial(port=port, baudrate=baud, timeout=timeout)
            ser.flush()
            time.sleep(2)
            ser.write(b'\x05')

            response = ser.read(1)
            if (debug): print(response)
            if(response == b'\x06'):
                if(debug): print(response)
                ser.write(b'\x06')
                print("Codex Serial:Bağlantı Kuruldu!")
                try:
                    response = ser.read(1)
                    if (response == b'\x91'):
                        print("Codex Serial:Cihaz Otomatik Ayar Alımını Desteklediğini Belirtiyor")
                    else: pass
                except:
                    pass

            elif(response == b'\x15'):
                if (debug): print(response)
                print("Codex Serial:Cihaz Erişim İsteğini Reddetti!")
        except serial.serialutil.SerialException as hata_kodu1:
            if (debug): print(response)
            print(
                f"Upss! Codex Serial Arduinoya Bağlanamadı Şu Anki Ayarlanmış port:{port} | Ham Hata Kodu:{hata_kodu1}")
            exit()

    if mode == 2:
        try:
            ser = serial.Serial(port=port, baudrate=baud, timeout=timeout)
            ser.flush()
            time.sleep(2)
            ser.write(b'\x05')

            response = ser.read(1)
            if (debug): print(response)
            if(response == b'\x06'):
                if(debug): print(response)
                ser.write(b'\x06')
                print("Codex Serial:Bağlantı Kuruldu!")
                print("Otomatik Ayar Alma Komutu Gönderiliyor...")
                response = ser.read(1)

                if(response == b'\x91'):
                    ser.write(b'\x90')
                    ser.flush()

                    response = ser.readline()
                    try:
                        ayar = json.loads(response.decode("utf-8").strip())
                    except json.decoder.JSONDecodeError as hata_kodu:
                        print("hata")
                        print(hata_kodu)
                        print(response)
                    except Exception as hata_kodu:
                        print("Bilinmeyen hata!")
                        print(hata_kodu)
                        print(response)
                        print("Kapatılıyor...")
                        kapat()

                    print(f"Ayarlar Alındı! Alınan Ayarlar:{ayar}")
                    ser.flush()
                    if (debug): print(response)

                elif (response == b'\x15'):
                    if (debug): print(response)
                    print("Codex Serial:Cihaz Erişim İsteğini Reddetti!")
        except serial.serialutil.SerialException as hata_kodu1:
            if (debug): print(response)
            print(
                f"Upss! Codex Serial Arduinoya Bağlanamadı Şu Anki Ayarlanmış port:{port} | Ham Hata Kodu:{hata_kodu1}")
            exit()

def gonder_hizli(pos):
    ser.reset_input_buffer()
    ser.reset_output_buffer()
    if(ayar == ""):
        ser.write(f"{pos}!".encode())
        ser.flush()
        print(f"Codex Serial Gönderilen Açı:{pos}")
    else:
        veri = (f"{pos}{ayar['end_of_message']}")
        ser.write(veri.encode())
        ser.flush()
        print(f"Codex Serial Gönderilen Açı:{pos}")

def kapat():
    ser.close()
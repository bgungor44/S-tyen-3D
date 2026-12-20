@echo off
setlocal
cd /d "%~dp0"
title Nano Banana - Tek gorsel testi
set "agy=%LOCALAPPDATA%\agy\bin\agy.exe"
if not exist "%agy%" goto missing
if not exist "front.jpeg" goto missing
if /i "%~1"=="--check" (echo OK & exit /b 0)
echo Tek on gorunus testi. Gemini aciliyor...
"%agy%" -i "Bu tek bir Nano Banana CLI testidir. Yalnizca bu klasordeki front.jpeg dosyasini referans al. image-generator ile Nano Banana kullanarak tek bir kare katalog fotografi uret. Gorseldeki pudra rengi sutyenin simetrik on gorunusunu koru. Plastik mankeni ve siyah sallanan etiketi kaldir. Ince fitilleri, ortadaki kucuk cicegi, kap seklini, askilari ve rengi aynen koru. Kirik beyaz fon. Tek uretim denemesi yap, hata olursa tekrar deneme. Baska bir model veya web kullanma. Orijinali degistirme. Sonucu bu klasorde sonuc.txt dosyasina kaydet ve Turkce ekranda goster. Basariliysa URETILDI yaz ve uretilen dosyanin tam yolunu belirt. Hata varsa HATA yaz ve tam hata kodu ile mesajini ekle. Gizli bilgi yazma."
echo Test oturumu kapandi.
pause
exit /b
:missing
echo agy.exe veya front.jpeg bulunamadi.
pause

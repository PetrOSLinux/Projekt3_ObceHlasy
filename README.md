Vážený uživateli,

pro spuštění programu na zobrazení počtů uživatelských hlasů jednotlivých stran individuálních obcí kraje Vašeho linku proveďte, prosím, následující instrukce:



1\. Stažení projektu- stáhněte soubor Obce\_hlasy.zip a extrahujte, otevřete danou složku, klikněte pravým tlačítkem do složky a klikněte na Otevřít v Terminálu.

2\. Import nutných knihoven- otevřete se Váš příkazový řádek a v něm pro import potřebných knihoven uveďte následující příkaz pip install -r .\\requirements.txt

3\. Po importu knihoven pro spuštění programu a vytvoření požadovaného stažení volebních dat uveďte do příkazového řádku dále Váš požadovaný odkaz (v uzavřených uvozovkách "odkaz") daného okresu a za ním Vámi navržený požadovaný název cíleného .csv souboru se staženými databázemi, např.

python main.py "https://www.volby.cz/pls/ps2017nss/ps32?xjazyk=CZ\&xkraj=12\&xnumnuts=7103" Prostejov.csv

4\. Program pro Vás vytvoří ve složce tohoto programu nový NazevMesta.csv soubor s tabulkami počtů hlasů jednotlivých stran všech obcí Vašeho odkazu požadovaného města. Dokument lze snadno zobrazit v textovém editoru, ale pro řádné zobrazení v Excelu následujte prosím následujících pár kroků:



1\. Vytvořte nový Excel soubor

2\. Vyberte možnost Data > Z textu

3\. Vyberte vytvořený .csv soubor a importujte ho

4\. Otevře se okno rozhraní importu textu, kde označte "ohraničený" a klikněte na Další

5\. Na dalším okně odznačte TAB možnost, vyberte ČÁRKA možnost a klikněte na Další

6\. Klikněte na Dokončit

7\. Jako poslední klikněte na OK.


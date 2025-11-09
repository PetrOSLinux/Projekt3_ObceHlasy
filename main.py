from requests import get
from bs4 import BeautifulSoup 
import csv
import argparse

def zmena_hrefu(hrefzacka): #vytvoreni kompletniho ahref linku
    href_init = "https://www.volby.cz/pls/ps2017nss/"
    href_bezampu = hrefzacka.replace("amp;","")
    slouceny_link = href_init + href_bezampu
    return(slouceny_link)

def hidden_tables_together(tab_all, tab_new): #secteni obsahu hidden stranek tech vice tabulek okrsku i pod okrskem
    if len(tab_all) == 0:
        tab_all = tab_new
    else:
        for var in range(0, len(tab_new)):
            tab_all[var] = int(tab_all[var]) + int(tab_new[var])
    return(tab_all)


#zahlavi prvniho radku tvorene tabulky obsahujici nazvy sloupcu
def zahlavi_prvniradek(deeplink):#tady bude ten odkaz ten deeplink z a href
    odkazobce = get(deeplink)
    #prevod stazene stranky na jeji text a rozdeleni na tagy
    stazenastranka= BeautifulSoup(odkazobce.text, features = "html.parser")
    #identifikace tabulek se stranami a jejich hlasy
    vsechny_td = stazenastranka.find_all('td', headers="t1sa1 t1sb2")
    vsechny_td2 = stazenastranka.find_all('td', headers="t2sa1 t2sb2")

    for each in vsechny_td:
        seznamy[0].append(each.text)#prida do zahlavi seznamu nazvy stran
    for each in vsechny_td2:
        if each.text == '-':
            pass
        else:
            seznamy[0].append(each.text)


def pocty_stran_hlasu(novejlink):#novejlink je odkaz dane obce na jeji stranku s tabulkou poctu hlasu
    odkazobce2 = get(novejlink)
    stazenastranka= BeautifulSoup(odkazobce2.text, features = "html.parser")
    hlasy_stran1 = stazenastranka.find_all('td', headers="t1sa2 t1sb3")
    #kdyz nebude pritomna hlasova tabulka jsou okrsky dal skryte tak dohledat
    if hlasy_stran1 == []:
        return("No tables") #dole v kodu to najde dal pocet stran z tech skrytych ahrefu okrsku
    else: #tabulky tam jsou tak se naprimo vytahnou hlasy a hodnoty se pridaji do seznamu hodnot radku dane obce
        hlasy_stran1 = stazenastranka.find_all('td', headers="t1sa2 t1sb3")
        hlasy_stran2 = stazenastranka.find_all('td', headers="t2sa2 t2sb3")
        hlasy = []
        #pridame do seznamu outputu ty pocty obalek a volicu
        volici_v_seznamu = stazenastranka.find('td', headers="sa2").text
        volici_cislo = volici_v_seznamu.replace("\xa0","")
        hlasy.append(volici_cislo)
        #pridame do konecneho seznamu vydane obalky
        vydane_obalky = stazenastranka.find('td', headers="sa3").text
        #obalky maji bug napr v chabarovicich 2 tak misto 1048 v tabulce ukazuje misto 10 to ukazuje \xa0 jako mezeru v tom cisle tak to \xa0 nahradit nicim at se muzou podokrsky secit jako int
        obalky_cislo = vydane_obalky.replace("\xa0","")
        hlasy.append(obalky_cislo)
        #pridame platne hlasy
        platne_hlasy = stazenastranka.find('td', headers="sa6").text
        hlasy_cislo = platne_hlasy.replace("\xa0","")
        hlasy.append(hlasy_cislo)
        #ted se pridaji hlasy vsech stran
        for evry in hlasy_stran1: #a do toho delkalist alias -1 se pridavaj ty pocty tech stran..
            hlasy.append(evry.text)#prida cisla stran do noveho listu dalsiho indexu nasledujicim po ID a jmene obce
        for evry in hlasy_stran2:
            if evry.text == '-':
                pass
            else:
                hlasy.append(evry.text)
        return(hlasy) 

#_______________________PROGRAM____________________________________
#vstup do souboru pres terminal zadanim pozadovanych parametru v posloupnosti python main.py odkazvoleb nazevsouboru
parser = argparse.ArgumentParser('Nutno zadat i nazev pozadovaneho odkazu (v uzavrenych uvozovkach) a zadat nazev ciloveho souboru, napr:  python main.py "https://www.volby.cz/pls/ps2017nss/ps32?xjazyk=CZ&xkraj=12&xnumnuts=7103" Prostejov.csv"')
parser.add_argument(action="store", dest="link", help="Zadejte nazev pozadovaneho html odkazu")

parser.add_argument(action="store", dest="soubor", help="Zadejte nazev pozadovaneho ciloveho souboru")

argumenty = parser.parse_args()

#prevod argumentu terminalu na pyth souborove promenne
odkaz = argumenty.link #link z toho argparsu z intro terminalu
nazev_souboru = argumenty.soubor

#vytvoreni csv souboru na zacatku skriptu s weckem a dole pridavky ackem
with open (nazev_souboru, mode="w", encoding="utf-8") as tvorba_dok:
    zapis = csv.writer(tvorba_dok)

#zde jde odkaz 1 co uzivatel zada argumentove pro mesto
stranka = get(odkaz)
rozdelene_tagy= BeautifulSoup(stranka.text, features = "html.parser")

#Vytvoreni seznamu do ktereho se bude psat vsechny hledane hodnoty a z nej se vytvori konecny csv soubor
seznamy=[['Kód','Obec', 'Voliči v seznamu', 'Vydané obálky', 'Platné hlasy']] 

#------tohle najde IDcka a nazvy z ty tabulky prvniho linku a vlozi je do prvniho a druhyho sloupce, kazdej jako novej seznam do seznamy
obec = rozdelene_tagy.find_all('td', headers="t1sa1 t1sb2")
obec2 = rozdelene_tagy.find_all('td', headers="t2sa1 t2sb2")
obec3= rozdelene_tagy.find_all('td', headers="t3sa1 t3sb2")

for eac in obec2: #pridani tabulek obci do jednoho listu a do konecneho seznamu
    if eac.text == '-':
        pass
    else:
        obec.append(eac)
for evr in obec3:
    if evr.text == '-':
        pass
    else:
        obec.append(evr)

#oparentovani seznamu vsech obci a z nej vybrani ID, jmena a ahrefu
for kazd in obec: 
    parentt = kazd.parent
    parent_ochildovat= list(parentt.children)
    obsah_id = (parent_ochildovat[1]).text 
    nazev_obce= (parent_ochildovat[3]).text 
    ahrefos = (parent_ochildovat[5]).find('a')['href'] 
    novejlink = zmena_hrefu(ahrefos) #premena ahref linku na pristupnou verzi ale stazeni nefunguje vsude nekde maji okrsky podokrsky  viz No tables
    konecny_seznam = [obsah_id, nazev_obce] #seznam s id a nazvem dane obce
   # pridani hlasu vsech okrsku do konecneho seznamu k dane obci
    if pocty_stran_hlasu(novejlink) == "No tables":
        #neni tam prvni tabulka stranova tak budou schovane v tech hidden ahrefech podokrsku tak stahnout pocty stran z techto ahrefu tech podokrsku
        obsah_novejlink = BeautifulSoup((get(novejlink)).text, features = "html.parser") #stazeni obsahu ty novystranky aby se mohlo hledat ahref
        hidden_links = obsah_novejlink.find_all('td', {"class":"cislo", "headers":"s1"})#to najde vsechny ty td kde sou skryty ty a href tak z kazdyho udelat tu tabulku
        cisel_seznam = [] #seznam pro secteni tabulek vsech podokrsku
        for eah in hidden_links: #integrace dat z hidden ahrefu podokrsku
            ahref_skryt = eah.find('a')['href'] #stahne ten ahref podokrsku
            linkprepsan = zmena_hrefu(ahref_skryt) #ahref_skryt zmeni na pristupny a z nej vytahnout tu tabulku
            hidden_tabulka_nova = pocty_stran_hlasu(linkprepsan)
            #secteni podokrskovych hidden tabulek 
            cisel_seznam = hidden_tables_together(cisel_seznam, hidden_tabulka_nova)
    else:
        cisel_seznam = pocty_stran_hlasu(novejlink) #pripise cisla tech hlasu ke konecnemu seznamu a kdyz tam nebudou hned tabulky tak to hleda dal v tech hidden ahrefech podokrsku a sbira hlasy z dalsich odkazu
    for cislo in cisel_seznam: 
        konecny_seznam.append(cislo)
    seznamy.append(konecny_seznam)#vlozeni seznamu individualni obce do seznamy celeho dokumentu
    
#Pro dokonceni zahlavi hlavni tabulky tak do seznamy prvniho listu vlozime seznam tech stran z ahrefu danych okrsku
zahlavi_prvniradek(novejlink)


#vytvoreni csv souboru a pripsani vsech sesbiranych dat do jeho obsahu
with open(nazev_souboru, mode="a", encoding="UTF-8") as dani_poctu:
    for varj in seznamy:
        zaps = csv.writer(dani_poctu, delimiter=",")
        zaps.writerow(varj)

import streamlit as st
import matplotlib.pyplot as plt
import matplotlib.patches as patches
import random

# Tytuł aplikacji Streamlit
st.title("Kreator Świętego Mikołaja 🎅")
st.write("Dostosuj parametry Mikołaja za pomocą panelu bocznego i wygeneruj obrazek.")

# --- PANEL BOCZNY (KONTROLA PARAMETRÓW) ---
st.sidebar.header("Ustawienia wyglądu")

# 1. Wybór koloru skóry
kolor_skory = st.sidebar.color_picker("Kolor skóry Mikołaja", "#FFD0A0")

# 2. Liczba prezentów w worku (wpływa na rozmiar i elementy dekoracyjne worka)
liczba_prezentow = st.sidebar.slider("Liczba prezentów w worku", min_value=1, max_value=10, value=3)

# 3. Liczba płatków śniegu
liczba_sniezynek = st.sidebar.slider("Ilość śniegu w tle", min_value=10, max_value=300, value=100)

# 4. Wybór odcienia granatowego tła
kolor_tla = st.sidebar.color_picker("Kolor tła (nocne niebo)", "#10294D")

# 5. Tekst życzeń
tekst_zychen = st.sidebar.text_input("Napis na obrazku", "WESOŁYCH ŚWIĄT!")

# --- GENEROWANIE WYKRESU ---
fig, ax = plt.subplots(figsize=(10, 10))
ax.set_facecolor(kolor_tla)
fig.patch.set_facecolor(kolor_tla)

# Rysowanie choinek w tle
for x in [-4, 4]:
    # Pień
    pien = patches.Rectangle((x - 0.15, -3), 0.3, 1, color="#654321")
    ax.add_patch(pien)
    # Warstwy igliwia
    for y in [-2, -1, 0]:
        trojkat = patches.Polygon(
            [(x, y + 1.5), (x - 1, y), (x + 1, y)],
            color="#087A35"
        )
        ax.add_patch(trojkat)

# Generowanie śniegu na podstawie wybranego suwaka
random.seed(42)  # stałe ziarno, aby śnieg nie przeskakiwał drastycznie przy każdej zmianie suwaka
for i in range(liczba_sniezynek):
    x_snieg = random.uniform(-5, 5)
    y_snieg = random.uniform(-5, 5)
    rozmiar = random.uniform(0.02, 0.07)
    kolor_sniegu = "white" if i % 2 == 0 else "#BDEBFF"
    
    kolo_sniegu = patches.Circle((x_snieg, y_snieg), rozmiar, color=kolor_sniegu)
    ax.add_patch(kolo_sniegu)

# Rysowanie worka na prezenty (skalowanie na podstawie liczby prezentów)
wielkosc_worka_mnoznik = 0.7 + (liczba_prezentow * 0.08)
worek_dol = patches.Circle((2.8, -0.5), 1.1 * wielkosc_worka_mnoznik, color="#8B4513")
worek_gora = patches.Circle((2.8, 0.5), 0.45 * wielkosc_worka_mnoznik, color="#A0522D")
ax.add_patch(worek_dol)
ax.add_patch(worek_gora)

# Wstążka na worku
wstazka = patches.Rectangle((2.7, -1.4), 0.2, 1.8, color="gold")
ax.add_patch(wstazka)

# Czerwony strój Mikołaja
tulow = patches.Rectangle((-1.3, -2.5), 2.6, 3.5, color="red")
ax.add_patch(tulow)

# Pas
pas_bialy = patches.Rectangle((-1.3, -1.5), 2.6, 0.3, color="white")
pas_czarny = patches.Rectangle((-1.3, -1.8), 2.6, 0.3, color="black")
klamra = patches.Rectangle((-0.25, -1.8), 0.5, 0.3, color="gold")
ax.add_patch(pas_bialy)
ax.add_patch(pas_czarny)
ax.add_patch(klamra)

# Głowa i uszy z dynamicznym kolorem skóry
glowa = patches.Circle((0, 1.7), 1.0, color=kolor_skory)
ucho_l = patches.Circle((-0.95, 1.6), 0.2, color=kolor_skory)
ucho_p = patches.Circle((0.95, 1.6), 0.2, color=kolor_skory)
ax.add_patch(glowa)
ax.add_patch(ucho_l)
ax.add_patch(ucho_p)

# Oczy i nos
oko_l = patches.Circle((-0.35, 1.9), 0.09, color="black")
oko_p = patches.Circle((0.35, 1.9), 0.09, color="black")
nos = patches.Circle((0, 1.55), 0.16, color="#E67E75")
ax.add_patch(oko_l)
ax.add_patch(oko_p)
ax.add_patch(nos)

# Broda i wąsy
broda = patches.Polygon(
    [(-0.8, 1.3), (-0.7, 0.4), (0, -0.2),
     (0.7, 0.4), (0.8, 1.3), (0.4, 1.1),
     (0, 1.25), (-0.4, 1.1)],
    color="white"
)
ax.add_patch(broda)

wasy_l = patches.Circle((-0.2, 1.35), 0.22, color="white")
wasy_p = patches.Circle((0.2, 1.35), 0.22, color="white")
ax.add_patch(wasy_l)
ax.add_patch(wasy_p)

# Czapka Mikołaja
czapka = patches.Polygon(
    [(-0.9, 2.3), (0.8, 2.3), (0.5, 3.5)],
    color="red"
)
obszycie_czapki = patches.Rectangle((-0.95, 2.25), 1.9, 0.25, color="white")
pompon = patches.Circle((0.5, 3.5), 0.22, color="white")
ax.add_patch(czapka)
ax.add_patch(obszycie_czapki)
ax.add_patch(pompon)

# Ręce i dłonie
ramie_l = patches.FancyBboxPatch((-2.1, -0.5), 1.0, 0.35, boxstyle="round,pad=0.1,rounding_size=0.2", color="red")
ramie_p = patches.FancyBboxPatch((1.1, -0.5), 1.0, 0.35, boxstyle="round,pad=0.1,rounding_size=0.2", color="red")
mankiet_l = patches.Rectangle((-2.0, -0.65), 0.35, 0.3, color="white")
mankiet_p = patches.Rectangle((1.65, -0.65), 0.35, 0.3, color="white")
dlon_l = patches.Circle((-2.1, -0.5), 0.22, color=kolor_skory)
dlon_p = patches.Circle((2.1, -0.5), 0.22, color=kolor_skory)
ax.add_patch(ramie_l)
ax.add_patch(ramie_p)
ax.add_patch(mankiet_l)
ax.add_patch(mankiet_p)
ax.add_patch(dlon_l)
ax.add_patch(dlon_p)

# Nogi i buty
noga_l = patches.Rectangle((-0.9, -3.2), 0.75, 0.9, color="red")
noga_p = patches.Rectangle((0.15, -3.2), 0.75, 0.9, color="red")
but_l = patches.Circle((-0.5, -3.3), 0.4, color="black")
but_p = patches.Circle((0.5, -3.3), 0.4, color="black")
futerko_but_l = patches.Rectangle((-0.9, -2.9), 0.75, 0.2, color="white")
futerko_but_p = patches.Rectangle((0.15, -2.9), 0.75, 0.2, color="white")
ax.add_patch(noga_l)
ax.add_patch(noga_p)
ax.add_patch(but_l)
ax.add_patch(but_p)
ax.add_patch(futerko_but_l)
ax.add_patch(futerko_but_p)

# Dodatkowy element: wizualizacja prezentów wystających z worka
for pr_id in range(liczba_prezentow):
    offset_x = (pr_id % 3) * 0.25
    offset_y = (pr_id // 3) * 0.25
    prezent = patches.Rectangle((2.4 + offset_x, 0.4 + offset_y), 0.3, 0.3, color=random.choice(["#FF3333", "#33CC33", "#3333FF", "#FFFF33"]))
    ax.add_patch(prezent)

# Napis ze Streamlitowej zmiennej
ax.text(0, 4.3, tekst_zychen, fontsize=22, color="gold", ha="center", fontweight="bold")

# Ustawienia kadrowania
ax.set_xlim(-5, 5)
ax.set_ylim(-5, 5)
ax.set_aspect("equal")
ax.axis("off")

# Wyświetlenie obrazka w Streamlit
st.pyplot(fig)

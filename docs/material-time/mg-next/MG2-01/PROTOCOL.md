# MG-REL-02 — approved frozen protocol

# 2. Kontekst, który otrzymuje każdy agent

## 2.1. Workspace i właściciele badań

Katalog roboczy:

```text
/home/ppotepa/git/labs/physics
```

| Repozytorium | Odpowiedzialność |
|---|---|
| `SPECIAL-THEORY-OF-OBJECTIVITY` | Główny kod, matematyka, eksperymenty MIDDLEGROUND |
| `clickbytes` | Koordynacja, graf zależności, status kampanii |
| `objectivity` | Interpretacja teoretyczna i niezmienniki |
| `time-matters` | Czas, zegary, kalibracja, ograniczenia dyspersji |
| `PRISM` | Identyfikowalność modeli i obserwabli |
| `SEED-G` | Graf zależności matematycznych i wiedzy |
| `FRACTALS` | Metody symulacji wieloskalowej i diagnostyka geometrii |

Główny katalog nowych badań:

```text
SPECIAL-THEORY-OF-OBJECTIVITY/docs/material-time/mg-next/
```

Istniejąca dokumentacja i wyniki pozostają źródłem poprzedniej kampanii. Nowa kampania otrzymuje identyfikator **MG-REL-02**, a jej zadania zaczynają się od `MG2-`.

## 2.2. Stan początkowy

Poprzednia iteracja zakończyła się następującymi wynikami.

| Wynik | Znaczenie dla nowej kampanii |
|---|---|
| 0/120 wcześniejszych testów organizacji geometrii zakończonych sukcesem | Lokalne działania na grafach dotychczas nie wykazały emergencji rozciągłej geometrii. |
| Ograniczenie entropowe dla pełnego zespołu grafów regularnych | Ekstensywny Hamiltonian w ustalonej temperaturze może nie wystarczyć do selekcji rodzin geometrii. |
| Ograniczenie przygotowania stanu o dużej entropii | Początkowa koherencja, ograniczenie dostępnych stanów lub mechanizm eksportu entropii są potencjalnie istotnymi założeniami. |
| Gaussowska rodzina CSG została wykluczona w określonym zakresie | Zgodność jednej statystyki przyczynowej jest niewystarczająca. |
| Dynamika koherentna i interferencja zmieniają prawdopodobieństwa grafów | Selekcja konfiguracji zależy od operatora dynamiki. |
| Asynchroniczny wzrost grafów wykazuje trwałe plateau spektralne | Jest kandydatem do dalszego badania, przy zachowaniu kontroli pułapek i wąskich gardeł. |
| Narzucona dynamika harmoniczna daje dla D średnio \(z\approx1{,}52\) | Dotychczasowy mechanizm nie odtwarza relatywistycznego skalowania propagacji. |
| Identyfikowalność geometrii i zegara wymaga niezależnych kalibracji | Czas obliczeniowy, czas dyfuzji i fizyczny czas własny trzeba rozdzielić. |

## 2.3. Najważniejsze wyniki liczbowe do zachowania

Poprzednie badanie osiągnęło grafy o 37 326 węzłach.

- Asynchroniczny graf diamond D: plateau wymiaru spektralnego 11,125 i 12,5 oktawy w dwóch sprawdzonych historiach.
- Graf T zawierający strukturalne pułapki: plateau 10,375 oktawy w obu sprawdzonych historiach.
- Warunkowy wykładnik harmonicznej dynamiki falowej:
  - D asynchroniczny: \(z=1{,}521\pm0{,}044\).
  - T asynchroniczny: \(z=2{,}107\pm0{,}055\).
  - Ścieżka kontrolna: \(z\approx1{,}023\).
  - Ścieżka z dokładnymi odległościami: \(z\approx1{,}00052\).

Wyższe rzędy obliczeń widmowych potwierdziły trwałość plateau w tych samych historiach. Stanowią kontrolę zbieżności numerycznej. Nowe niezależne realizacje muszą mieć inne ziarna.

## 2.4. Źródła przekazywane wprost agentom

Agent otrzymuje listę konkretnych plików potrzebnych w jego pakiecie. Nie szuka samodzielnie odpowiedniego miejsca w innych repozytoriach.

Główny manifest wcześniejszej kampanii:

[mg-evidence-manifest-2026-12-19.json](/home/ppotepa/git/labs/physics/SPECIAL-THEORY-OF-OBJECTIVITY/docs/material-time/mg-evidence-manifest-2026-12-19.json)

SHA-256:

```text
9fbd67941f208ea970d08d7e19976967dc17001b9893fd9250a0f9033075b7b6
```

Manifest identyfikuje 64 artefakty źródłowe i powiązane raporty `time-matters`. Nowe wyniki znajdują się na lokalnych gałęziach badawczych. Rewizja bazowa STO `f958ecc` poprzedza te artefakty, dlatego identyfikację wyników należy opierać także na ich hashach.

Podstawowy raport kampanii:

[MIDDLEGROUND_ITERATION_2026-12-19.md](/home/ppotepa/git/labs/physics/clickbytes/physics/MIDDLEGROUND_ITERATION_2026-12-19.md)

## 2.5. Zasady obowiązujące wszystkich agentów

- Każdy model otrzymuje jawne założenia, identyfikator i powiązanie z modelem poprzednim.
- Parametry, kryteria sukcesu i kontrprzykłady zamrażamy przed obliczeniami.
- Nie dostosowujemy kryteriów do uzyskanych wyników.
- Zachowujemy wszystkie negatywne wyniki, odrzucone realizacje i rozbieżności.
- Powtórzenie programu jest reprodukcją numeryczną. Niezależna implementacja lub niezależne wyprowadzenie jest osobnym poziomem weryfikacji.
- Wszystkie obliczenia są w pierwszej kolejności bezwymiarowe.
- Nie utożsamiamy liczby aktualizacji grafu z czasem fizycznym.
- Nie utożsamiamy matematycznej przerwy spektralnej z masą cząstki.
- Nie utożsamiamy wymiaru spektralnego z liczbą wymiarów przestrzeni.
- Nie utożsamiamy \(z=1\) z pełną symetrią Lorentza.
- Nie rozwijamy GERG.

Każde twierdzenie otrzymuje status:

`ESTABLISHED`, `DERIVED`, `COMPUTED`, `REPRODUCED`, `CONDITIONAL`, `HYPOTHESIS`, `OPEN`, `REFUTED` lub `UNDERDETERMINED`.

---

# 5. MG2-00 — przygotowanie samowystarczalnych pakietów

**Właściciel:** koordynator.

**Cel:** agenci mogą rozpocząć pracę bez rekonstruowania historii poprzedniego researchu.

## Zadania

1. Zweryfikować manifest źródłowy i jego hashe.
2. Zapisać dokładne rewizje repozytoriów oraz stan lokalnych zmian.
3. Zachować istniejące gałęzie i artefakty.
4. Utworzyć katalog kampanii i pakiety z instrukcjami dla każdego agenta.
5. Zarejestrować nowe węzły jako rozszerzenie dotychczasowego grafu 38 zadań.
6. Zarejestrować rodziców modeli i przestrzegać obowiązującej polityki głębokości mutacji D6.

## Stan środowiska

Ostatnio stwierdzono:

- 16 logicznych CPU.
- Około 30 GiB RAM.
- Python 3.13.5.
- NumPy 2.2.4.
- SciPy 1.15.3.
- Brak potwierdzonego dostępu do CUDA.

Domyślne wykonanie CPU w FP64.

```bash
export OPENBLAS_NUM_THREADS=1
export OMP_NUM_THREADS=1
export MKL_NUM_THREADS=1
```

Maksymalnie trzy jednoczesne procesy badawcze, domyślny limit pamięci 3 GiB na proces. Koordynator zwiększa limit dopiero po sprawdzeniu dostępnej pamięci.

## Struktura rezultatów

Każdy pakiet otrzymuje osobny katalog:

```text
MG2-XX/
    PROTOCOL.md
    protocol.sha256
    run.py
    results.json
    READOUT.md
    REVIEW.md
```

`PROTOCOL.md` powstaje i otrzymuje hash przed implementacją i obliczeniami. Koordynator zachowuje go jako osobny checkpoint zgodnie z zasadami repozytorium. Zmiany po uzyskaniu wyniku wymagają nowego protokołu.

Każdy `results.json` zawiera:

- identyfikator modelu;
- parametry i założenia;
- ziarna;
- rozmiary układów;
- wyniki wszystkich realizacji;
- wyniki kontroli;
- niepewność numeryczną i statystyczną;
- wykonane polecenia;
- czas obliczeń;
- przyczyny przerwania lub niezaliczenia;
- hashe danych, protokołów i kodu.

Ziarna nowej kampanii stosują niezależną przestrzeń:

```python
np.random.SeedSequence(
    [20261220, packet_id, model_id, replicate_id, stream_id]
)
```

Osobne strumienie dla wzrostu, stanu materii, perturbacji, estymacji spektralnych i próbkowania obserwabli. Modele porównywane parami otrzymują wspólne strumienie tam, gdzie jest to matematycznie uzasadnione.

---

# 6. MG2-01 — czy geometria jest odporna na lokalne perturbacje?

**Agent A. Priorytet: 10/10.**

To najważniejszy pierwszy eksperyment. Jeżeli obserwowana geometria rozpada się przy niewielkiej zmianie relacji, potrzebujemy mechanizmu jej stabilizacji.

## 6.1. Dokładna definicja istniejących modeli

Początkowy graf składa się z jednej krawędzi pomiędzy węzłami 0 i 1.

Każde zastąpienie krawędzi tworzy cztery nowe węzły i sześć krawędzi.

### Model D — diamond

```python
D = [
    (0, 2),
    (2, 3),
    (3, 5),
    (2, 4),
    (4, 5),
    (5, 1),
]
```

Odległość między terminalami gadgetu wynosi 4. Rezystancja efektywna przy jednostkowych oporach krawędzi wynosi 3.

### Model T — dangling-cycle

```python
T = [
    (0, 2),
    (2, 1),
    (2, 3),
    (3, 4),
    (4, 5),
    (5, 3),
]
```

Odległość terminali wynosi 2, rezystancja efektywna 2. Model zawiera cykl odgałęziony od głównego połączenia i działa jako kontrola strukturalnych pułapek.

W obu modelach maksymalny stopień węzła wynosi 3. Liczba dodawanych węzłów i krawędzi oraz rozkłady stopni są dopasowane.

Istniejący generator:

`docs/material-time/relational_growth_grammar.py`

Zasady generowania:

- Synchronous: każda krawędź obecna na początku rundy jest zastąpiona jeden raz.
- Asynchronous: wybieramy jedną krawędź jednostajnie z aktualnego grafu i zastępujemy ją wybranym gadgetem.

## 6.2. Rozmiary

Niech \(M=6^g\) będzie liczbą krawędzi. Wtedy:

\[
N=2+\frac{4(6^g-1)}5.
\]

| Generacja | Węzły | Krawędzie |
|---:|---:|---:|
| 3 | 174 | 216 |
| 4 | 1 038 | 1 296 |
| 5 | 6 222 | 7 776 |
| 6 | 37 326 | 46 656 |
| 7 | 223 950 | 279 936 |

Generacja 7 stanowi opcjonalny, z góry określony test ekstrapolacji po zakończeniu generacji 6. Używamy metod rzadkich.

Nowe niezależne historie wzrostu: identyfikatory `31–36`.

## 6.3. Lokalna perturbacja zachowująca stopnie

Wybieramy ścieżkę czterech różnych węzłów:

\[
a-b-c-d.
\]

Zastępujemy krawędzie:

\[
(a,b),(c,d)
\]

krawędziami:

\[
(a,c),(b,d).
\]

Krawędź \(b-c\) pozostaje.

Warunki:

- Cztery węzły są różne.
- Nowe krawędzie wcześniej nie istnieją.
- Operacja nie tworzy pętli ani wielokrotnych krawędzi.
- Zachowuje stopnie wszystkich węzłów.
- Zachowuje spójność, ponieważ usunięte połączenia mają lokalne ścieżki zastępcze.

Wybór:

1. Jednostajnie wybrać zorientowaną krawędź centralną.
2. Jednostajnie wybrać sąsiada pierwszego końca poza drugim końcem.
3. Analogicznie wybrać sąsiada drugiego końca.
4. Wykonać poprawną operację lub zarejestrować odrzucenie.

Przy zachowanych stopniach krawędzi obie orientacje operacji mają symetryczne prawdopodobieństwa propozycji.

## 6.4. Siła perturbacji

Niech \(E_0\) będzie zbiorem krawędzi grafu początkowego.

\[
f_{\mathrm{changed}}=\frac{|E_0\setminus E|}{|E_0|}.
\]

Badamy:

```text
0%, 2%, 10%, 25%
```

netto zmienionych krawędzi.

Stop przy pierwszym osiągnięciu każdego progu. Maksymalnie `20 × M` prób na kolejny próg. Zapisać rzeczywistą liczbę zmienionych krawędzi, liczbę przyjętych operacji, odrzucenia oraz niedostępne przypadki.

Dzięki temu intensywność perturbacji jest porównywalna między rodzinami grafów.

## 6.5. Modele kontrolne

| Kontrola | Cel |
|---|---|
| D bez perturbacji | Odtworzenie wcześniejszego sygnału |
| T bez perturbacji i z perturbacją | Oddzielenie geometrii od pułapek |
| Synchronous D/T | Oddzielenie efektu gadgetu od harmonogramu wzrostu |
| Losowy graf z dopasowaną sekwencją stopni | Kontrola szybkiego wzrostu odległości i losowej topologii |
| Ścieżka o tej samej liczbie węzłów | Dokładny przypadek jednowymiarowej geometrii |

Losową kontrolę tworzymy przez losowe sparowanie półkrawędzi przy ustalonej sekwencji stopni, z odrzuceniem pętli, wielokrotnych krawędzi i niespójnych grafów. Limit 256 prób. Jeśli nie powstanie właściwy graf, wynik jest `BLOCKED`.

## 6.6. Obserwable geometryczne

### A. Odległość i wzrost objętości

Dla grafu \(G\) i węzła \(v\):

\[
V_v(r)=|\{u:d_G(u,v)\leq r\}|.
\]

Mierzymy rozkłady \(V_v(r)\) na 32 jednostajnie wybranych źródłach w grafie.

Promienie:

\[
r=1,2,4,8,16,32,64,128,\ldots
\]

aż do nasycenia objętości.

Do dopasowania lokalnego wymiaru używamy wyłącznie zakresu, w którym mediana \(V_v(r)\) mieści się między 8 a \(N/10\). Wymagamy czterech kolejnych promieni obejmujących trzy oktawy.

\[
d_H=\frac{d\log V(r)}{d\log r}.
\]

Niezależnie mierzymy średnią odległość \(L_N\) i dopasowujemy:

\[
L_N\propto N^\alpha.
\]

Porównujemy dopasowanie potęgowe z alternatywą:

\[
L_N=a+b\log N.
\]

Trzy mniejsze rozmiary służą do dopasowania, kolejny do sprawdzenia predykcji.

Nie wymuszamy \(d_H=3\).

### B. Wymiar spektralny

Dla macierzy sąsiedztwa \(A\) oraz macierzy stopni \(D_g\):

\[
\mathcal L=I-D_g^{-1/2}AD_g^{-1/2}.
\]

\[
P(t)=\frac1N\operatorname{Tr}e^{-t\mathcal L},
\]

\[
d_s(t)=-2\frac{d\log P(t)}{d\log t}.
\]

Zachowujemy dokładne wcześniejsze kryteria:

- \(d_s\geq0{,}8\).
- \(\left|d\log d_s/d\log t\right|\leq0{,}15\).
- \(P(t)\geq10/N\).
- Minimum dwie oktawy plateau.
- Uwzględnienie dwóch błędów standardowych estymacji.
- Kontrola zgodności dwóch niezależnych połówek prób.
- Kontrola zbieżności kolejnych rzędów Lanczosa.

Wykonanie:

- Dokładna diagonalizacja dla \(N\leq1038\).
- 32 próby Rademachera dla większych grafów.
- Podział 16+16.
- Rzędy SLQ 256/512.
- Dodatkowe 512/1024, kiedy wcześniejszy wynik jest ograniczony zbieżnością i pozwala na to budżet.
- Dokładna deflacja zera \(\sqrt{d_i/\sum_jd_j}\).

Gotowe funkcje referencyjne znajdują się w:

`docs/material-time/grammar_spectral.py`

### C. Pułapki i wąskie gardła

Sam długi czas powrotu do węzła może wynikać z topologicznych pułapek.

Mierzymy:

1. Liczbę mostów.
2. Rozkład rozmiarów komponentów powstałych po przecięciu mostu.
3. Ułamek węzłów w małych odgałęzieniach połączonych przez pojedynczy most.
4. Przewodność dla przekrojów mostowych.
5. Przewodność uzyskaną przez spectral sweep.

Definiujemy \(F_R\) jako ułamek węzłów należących do mniejszych stron przekrojów mostowych o rozmiarze nie większym niż \(R\). Badamy \(R=16,64\). Liczymy unię tych węzłów bez wielokrotnego zliczania.

To pozwala odróżniać długą geometrię od sieci z dużą liczbą małych pułapek.

### D. Lokalizacja modów

Wyznaczyć pełne podprzestrzenie najniższych dodatnich wartości własnych do rang co najmniej 8 i 16.

Dla ortogonalnego projektora \(P_{\mathrm{low}}\) rangi \(r\):

\[
\mathrm{PR}=
\frac{r^2}{N\sum_i(P_{\mathrm{low},ii})^2}.
\]

Wymagamy dwóch niezależnych inicjalizacji solvera, kontroli residuali i kompletności multipletu.

Jeżeli degeneracja nie została rozwiązana, wynik lokalizacji jest nieweryfikowalny.

Mierzymy także udział podprzestrzeni niskich modów w zidentyfikowanych pułapkach \(F_R\).

### E. Niezależny wymiar dynamiki dyfuzyjnej

Czas wyjścia losowego spaceru z kuli \(B(v,r)\) obliczamy niezależnie od śladu cieplnego.

Dla spaceru wykonującego kroki po krawędziach rozwiązujemy równanie Dirichleta:

\[
(D_g-A)_{B,B}\,T=d_B.
\]

Wektor \(d_B\) zawiera pełne stopnie węzłów. Poza kulą czas wyjścia wynosi zero.

\[
T_v(r)\propto r^{d_w}.
\]

Porównujemy empirycznie:

\[
d_s,\qquad d_H,\qquad d_w.
\]

Relacja

\[
d_s\approx\frac{2d_H}{d_w}
\]

jest dodatkowym testem zgodności przy odpowiednich założeniach skalowania. Nie stanowi uniwersalnej definicji którejkolwiek z wielkości.

## 6.7. Bramka G1

Przejście do kategorii **stabilnego kandydata geometrycznego** wymaga jednocześnie:

- Poprawnych testów spójności i zachowania stopni.
- Wzrostu odległości i objętości zgodnego z dodatnim wykładnikiem potęgowym w badanym zakresie.
- Stabilnego plateau spektralnego w co najmniej dwóch największych rozmiarach.
- Dodatkowej kontroli lokalizacji i pułapek.
- Rozróżnienia kandydata od losowego grafu i modelu T.
- Zachowania podstawowych własności po 10% zmianie relacji, w granicach prerejestrowanej tolerancji 20% dla wykładników i obserwabli skalowania.

Dla kontrolowanego screeningu wymagamy wspólnego zaliczenia przez co najmniej cztery z sześciu niezależnych historii. Wszystkie pozostałe historie są raportowane.

Tolerancje stanowią kryteria tej konkretnej kampanii. Nie są prawem fizyki.

Jeżeli D i T zachowują się równie dobrze, wynik pozostaje `UNDERDETERMINED`: potrzebny jest dodatkowy mechanizm rozróżniania geometrii od pułapek.

---


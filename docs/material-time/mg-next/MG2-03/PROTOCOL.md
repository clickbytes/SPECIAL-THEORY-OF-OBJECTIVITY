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

# 8. MG2-03 — asynchroniczny wzrost grafu sprzężony z materią

**Agent B. Priorytet: 10/10.**

Realizujemy model z MG2-02 na dużych grafach.

## 8.1. Główna pętla

```python
initialize_graph_with_one_edge()
initialize_two_matter_sectors()

while graph_size < target_size:
    edge = choose_edge_uniformly()

    endpoint_state = read_matter_state(edge)

    gadget = sample_D_or_T(
        conditional_partition_weights(endpoint_state)
    )

    new_vertices = replace_edge(edge, gadget)

    sample_conditional_matter_on_new_vertices()

    perform_four_local_heat_bath_updates()

    record_growth_event()
```

Cztery aktualizacje wykonujemy na jednostajnie wybranych węzłach z lokalnego zestawu sześciu węzłów gadgetu, z powtórzeniami.

W pojedynczej aktualizacji losujemy parę \((s_i,t_i)\) spośród czterech stanów według:

\[
P(s_i,t_i\mid\text{sąsiedzi})
\propto
e^{-\beta\sum_{j\sim i}U_{ij}}.
\]

Stany na początkowych dwóch węzłach są losowane niezależnie i jednostajnie.

Agent prowadzi dodatkową księgę składowych energii zmienionych przez dodanie węzłów, usunięcie krawędzi i aktualizacje materii. Wzrost stochastyczny jest procesem otwartym w sensie tego modelu. Nie przedstawiamy go jako izolowanej dynamiki zachowującej energię.

## 8.2. Obowiązkowe warianty

| Model | Reguła |
|---|---|
| C0 | Gadget D/T losowany z prawdopodobieństwem 1/2, bez wpływu materii na wybór. Materia ewoluuje na powstałym grafie. |
| C1 | Pełne sprzężenie przez lokalne \(Z_D,Z_T\). |
| C2 | Kontrola o takim samym składzie gadgetów jak C1, lecz z losowo przemieszczoną kolejnością ich zastosowań. |
| C3 | C1 bez dodatkowych aktualizacji starych stanów materii. |
| C4 | Materia wpływa na tempo wyboru relacji, ale gadget D/T pozostaje losowany jednostajnie. |

W C2 losujemy permutację sekwencji gadgetów osobno w blokach pomiędzy kolejnymi mierzalnymi rozmiarami. Zachowujemy liczbę D i T w każdym bloku. Rozdziela to efekt składu grafu od zależności jego organizacji przestrzennej od stanu materii.

W C4 krawędź wybieramy przy użyciu lokalnej wagi:

\[
w_{ij}=e^{-\eta U_{ij}},
\qquad \eta=0{,}25.
\]

Można zastosować jednostajne propozycje krawędzi z akceptacją proporcjonalną do \(w_{ij}\), ponieważ \(U_{ij}\geq0\). Limit 1000 prób na wybór. Brak wyboru zapisujemy jako błąd lub blokadę realizacji.

C4 bada alternatywny mechanizm, w którym materia zmienia harmonogram organizacji relacji.

## 8.3. Siatka obliczeniowa

- Rozmiary: 174, 1038, 6222 i 37 326.
- Osiem nowych niezależnych historii dla parametrów głównych.
- Historie `51–58`, osobne od MG2-01.
- Pełny zestaw geometrii dla wszystkich głównych historii.
- Kosztowne obliczenia spektralne dla prerejestrowanych historii `51–54`.
- Dodatkowa siatka \(\beta,\lambda\) dla rozmiarów 174 i 1038, bez wybierania parametrów na podstawie uzyskanego \(z\).

Wyniki zawierają również:

- udział gadgetów D i T;
- przestrzenny rozkład obu sektorów;
- korelacje spinowe;
- częstość lokalnych niezgodności;
- zależność między stanem materii a wyborem gadgetu;
- historię energii i zdarzeń.

## 8.4. Test odporności po wzroście

Na końcowych grafach badamy także lokalne operacje MG2-01.

Porównujemy:

- Operacje niezależne od materii.
- Operacje akceptowane zgodnie z:

\[
p_{\mathrm{accept}}=
\min(1,e^{-\beta\Delta U}),
\]

gdzie \(\Delta U\) jest zmianą energii dwóch usuwanych i dwóch dodawanych krawędzi.

To drugi mechanizm sprzężenia: materia może lokalnie stabilizować lub destabilizować wcześniej uformowaną topologię.

Mierzymy te same rzeczywiste progi zmienionych krawędzi, żeby nie pomylić odporności geometrii z małą liczbą przyjętych operacji.

## 8.5. Bramka G2

Agent odpowiada na trzy osobne pytania.

1. Czy materia rzeczywiście zmienia prawdopodobieństwa lokalnych konfiguracji?
2. Czy zmiana wykracza poza różnicę w liczbie gadgetów D i T?
3. Czy sprzężenie poprawia lub stabilizuje geometrię względem odpowiednich kontroli?

Pierwsze dwa pytania mogą zakończyć się pozytywnie również wtedy, gdy trzecie kończy się negatywnie.

Główną miarą porównania pułapek jest \(F_{64}\). Prerejestrowany ekran poprawy wymaga różnicy co najmniej 0,10 w korzystnym kierunku względem kontroli C2, z zachowaniem bramki G1. Raportujemy wszystkie inne obserwable i przedziały niepewności.

Porównania wykonywane są parami, według historii wzrostu. Przedziały bootstrap losują całe niezależne historie, a nie węzły jako niezależne obserwacje.

Jeżeli materia wpływa tylko na procent D i T, bez dalszej dyskryminacji geometrii, pozostaje to wartościowym wynikiem negatywnym.

---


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

# 11. MG2-06 — wspólna dynamika grafu i dwóch pól

**Agenci B i C. Priorytet: 10/10.**

Dotychczasowe eksperymenty często oddzielały organizację grafu od dynamiki falowej. Ten pakiet wprowadza jawny mechanizm sprzężenia z bilansem energii.

## 11.1. Ciągłe pola na grafie

Wprowadzamy dwa pola:

\[
q_{s,i},q_{t,i}
\]

i ich zmienne kanoniczne:

\[
p_{s,i},p_{t,i}.
\]

Hamiltonian:

\[
\begin{aligned}
H_{\mathrm{field}}={}&
\frac12\sum_i
\frac{p_{s,i}^2+p_{t,i}^2}{d_i}\\
&+\frac12\sum_{(i,j)}
\left[
J_s(\Delta q_s)^2+
J_t(\Delta q_t)^2
\right]\\
&+\frac{\lambda}{4}\sum_{(i,j)}
(\Delta q_s)^2(\Delta q_t)^2.
\end{aligned}
\]

Zachowujemy:

\[
J_s=1,\qquad J_t=4.
\]

Masa kinetyczna proporcjonalna do stopnia węzła \(d_i\) jest jawnym założeniem modelu. Pozwala odtworzyć wcześniejszy przypadek znormalizowanej macierzy Laplace’a przy \(\lambda=0\).

Model ciągły stanowi osobny wariant dynamiki materii względem dyskretnego modelu wzrostu MG2-03.

Człon sprzęgający jest dodatni dla \(\lambda\geq0\). Badamy \(\lambda=0\) i \(\lambda=1\).

## 11.2. Wyprowadzenie równań

Agent wyprowadza równania Hamiltona i niezależnie sprawdza pochodną siły metodą różnic skończonych.

Dla sektora \(s\):

\[
\dot q_{s,i}=\frac{p_{s,i}}{d_i},
\]

\[
\dot p_{s,i}
=
-\sum_{j\sim i}
\left[
J_s(q_{s,i}-q_{s,j})
+\frac{\lambda}{2}
(q_{s,i}-q_{s,j})(q_{t,i}-q_{t,j})^2
\right].
\]

Analogicznie dla \(t\).

Obowiązkowe wyprowadzenia:

- Dodatniość energii.
- Zachowanie jej przy stałym grafie.
- Niezależne symetrie przesunięcia obu pól.
- Dwie rodzinne zerowe mody ruchu.
- Współczynniki liniowe wokół konfiguracji zerowej.

Ponieważ człon sprzęgający ma rząd czwarty, liniaryzacja wokół zerowej konfiguracji pozostawia różne mikroskopowe współczynniki propagacji. Jest to konieczny kontrprzykład dla twierdzenia, że dowolne sprzężenie automatycznie wyrównuje prędkości.

## 11.3. Dynamiczna topologia z lokalnym magazynem energii

Wprowadzamy dodatkową nieujemną energię \(e_{ij}\) przypisaną każdej relacji.

\[
H_{\mathrm{total}}
=
H_{\mathrm{field}}+
\sum_{(i,j)}e_{ij}.
\]

Przy lokalnej operacji zamiany relacji z MG2-01:

1. Obliczamy \(\Delta H_{\mathrm{field}}\).
2. Zachowujemy chwilowe \(q,p\).
3. Zmieniamy energię na zachowanej krawędzi centralnej:

\[
e'_{bc}=e_{bc}-\Delta H_{\mathrm{field}}.
\]

4. Akceptujemy operację wyłącznie, gdy \(e'_{bc}\geq0\).
5. Energie usuniętych krawędzi przenosimy do odpowiednich nowych krawędzi przez określone odwracalne przypisanie.

Ponieważ stopnie węzłów pozostają zachowane, część kinetyczna nie doświadcza nagłej zmiany normalizacji.

Agent weryfikuje dokładną odwracalność operacji i zachowanie:

\[
H'_{\mathrm{total}}=H_{\mathrm{total}}.
\]

Magazyn relacji jest dodatkowym stopniem swobody konkurencyjnego modelu. Jego istnienie i pojemność stanowią jawne założenia.

## 11.4. Harmonogram dynamiki

Równania pól rozwiązujemy metodą velocity Verlet.

Kroki:

```text
dt = 0.02
dt = 0.01
dt = 0.005   — walidacja przypadków małych
```

Propozycje zmian topologii występują według procesu Poissona ze stałą szybkością na krawędź.

Warianty:

```text
r = 0
r = 0.01
r = 0.1
```

W modelu numerycznym \(r\) jest parametrem relacji pomiędzy dynamiką pól i zmianą grafu. Jego fizyczne pochodzenie pozostaje otwarte.

Początkowa energia magazynu na krawędź:

```text
e0 = 0.1
```

Gęstości energii pól:

```text
0.01 oraz 0.1
```

Rozpoczynamy od losowych konfiguracji o zerowym ważonym średnim przesunięciu i zerowym całkowitym pędzie każdego sektora. Skalujemy całą konfigurację do ustalonej energii przed ewolucją.

## 11.5. Eksperymenty kontrolne

| Wariant | Cel |
|---|---|
| Stały graf, \(\lambda=0\) | Dokładna kontrola dwóch niezależnych sektorów |
| Stały graf, \(\lambda=1\) | Wpływ oddziaływania materii |
| Dynamiczny graf, \(\lambda=0\) | Sprzężenie przez wspólną topologię bez bezpośredniej interakcji pól |
| Dynamiczny graf, \(\lambda=1\) | Pełny model |
| Brak emisji albo dostatecznej rezerwy relacyjnej | Kontrola odrzucenia zmiany o zbyt dużym koszcie energii |

Zaczynamy od 174 i 1038 węzłów. Następnie 6222, jeżeli kontrola numeryczna przejdzie.

Kryteria numeryczne:

- Brak rozłączenia grafu i przekroczenia stopnia.
- Nieujemna energia relacji.
- Zachowanie energii podczas operacji grafowej do \(10^{-10}\) względnie.
- Względny błąd energii całego przebiegu nie większy niż \(10^{-4}\).
- Porównanie dwóch kroków integracji i zachowania obserwabli.
- Zachowanie wszystkich odrzuconych propozycji.

## 11.6. Oczekiwane rozstrzygnięcie

Chcemy ustalić, czy graf reagujący na energię materii:

- stabilizuje strukturę;
- ulega nadmiernej reorganizacji;
- tworzy pułapki;
- zmienia dynamikę obu sektorów;
- zachowuje użyteczne relacje geometryczne.

To doświadczenie dostarcza jawnej dynamiki sprzężonej. Jej fizyczna interpretacja wciąż wymaga MG2-07 i MG2-08.

---


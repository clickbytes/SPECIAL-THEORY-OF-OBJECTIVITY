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

# 13. MG2-08 — niezależna ścieżka czasu i identyfikowalności

**Właściciel:** agent matematyczny pracujący w `time-matters`, przy współpracy PRISM.

**Priorytet: 9/10.**

Ten pakiet jest niezależny od sukcesu grafów, dlatego może przebiegać równolegle.

## 13.1. Znane ograniczenie

W poprzednim modelu obserwacyjnym:

\[
g'_{\mu\nu}=\Omega^2g_{\mu\nu}
\]

zachowuje strukturę przyczynową, a przy odpowiednim przeskalowaniu gęstości zdarzeń zachowuje ich obserwowane zliczenia.

Dla lokalnego modelu 1+1:

\[
\rho'=\rho\,\Omega^{-2}.
\]

Zmiana wspólnej skali może być również skompensowana przez nieznany współczynnik kalibracji zegara.

Poprzednie wyniki:

| Układ pomiarowy | Ranga |
|---|---:|
| Całe równoległe trajektorie | 3/6 |
| Trajektorie podzielone na odcinki | 6/6 |
| Wspólny nieznany współczynnik kalibracji | 6/7 |
| Zliczenia i zegary z nieznaną gęstością oraz kalibracją | 12/13 |
| Dodatkowa niezależna kalibracja | 13/13 |

Źródło:

`SPECIAL-THEORY-OF-OBJECTIVITY/docs/material-time/clock-volume-tomography-readout.md`

## 13.2. Zadania

1. Zdefiniować osobno licznik aktualizacji grafu, parametr Hamiltonianu, czas dyfuzji i wskazanie zegara.
2. Dla każdego proponowanego zegara wskazać obserwablę wewnętrzną, sposób jej odczytu i niezależną kalibrację.
3. Zbudować tabelę równoważności: które zmiany parametrów zachowują wszystkie obserwacje.
4. Wskazać kalibrację niezbędną do pomiaru dimensionless stosunków czasu oraz skali.
5. Przygotować ilościowy plan niezależnego pomiaru co najmniej dwóch różnych procesów na wspólnej trajektorii.
6. Zweryfikować, czy proponowany eksperyment zawiera niezależnie zmierzoną ścieżkę, prędkość, fazę zegara i model strat.

Bez rzeczywistych danych pakiet kończy się raportem identyfikowalności i listą brakujących pomiarów. Nie zastępujemy danych symulowanym potwierdzeniem fizycznym.

## 13.3. Obowiązkowy audyt istniejącej rozbieżności

`time-matters/tests/test_calibration_transfer.py::test_transfer_and_discovery_control`

Dotychczas:

- Ziarno 30: rozmiar rodziny 70 zamiast archiwalnych 68.
- Trzy zależne obserwable również ulegają niewielkiej zmianie.
- Wynik zbiorczy: 100 kwalifikujących się przypadków, 67 wygranych, 0 remisów.
- 39 wcześniejszych testów ukierunkowanych przeszło.
- Pełny natywny zestaw testów pozostaje niezaliczony i nieukończony.

Agent wykonuje:

```bash
cd /home/ppotepa/git/labs/physics/time-matters

OPENBLAS_NUM_THREADS=1 \
OMP_NUM_THREADS=1 \
PYTHONPATH=src \
python -m pytest -q tests/test_calibration_transfer.py
```

Następnie analizuje bezpośrednio:

```text
directions/d1-duration/calibration-transfer/reproduce.py
```

W szczególności funkcję `InferenceGrid.calibrate_counts`.

Należy porównać dla ziarna 30:

- podpisy i wartości próbek wejściowych;
- progi `er`, `es`;
- odległości kandydatów od progów;
- konkretne konfiguracje niewłączone w poprzednim wyniku;
- wersje NumPy i SciPy.

Zapisać rozbieżność i wpływ na rezultat badawczy. Korekta archiwalnego wyniku wymaga ustalenia przyczyny, a nie zwiększenia tolerancji w teście.

---


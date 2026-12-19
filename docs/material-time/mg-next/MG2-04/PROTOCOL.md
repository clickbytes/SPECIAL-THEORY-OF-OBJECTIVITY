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

# 9. MG2-04 — koherentna wersja lokalnej dynamiki

**Agent C. Priorytet: 9/10.**

Celem jest sprawdzenie, czy prawdziwa dynamika kwantowa daje informację inną niż wcześniejsza klasyczna selekcja lokalna.

## 9.1. Przestrzeń Hilberta

Używamy jednego gadgetu o dwóch ustalonych terminalach i czterech wewnętrznych węzłach.

Baza:

\[
|G,\mathbf s,\mathbf t\rangle.
\]

\(G\) przyjmuje wszystkie różne etykietowane realizacje D i T uzyskane przez permutację czterech wewnętrznych węzłów.

Oczekiwany wynik enumeracji:

- 12 różnych etykietowanych D.
- 12 różnych etykietowanych T.
- 256 konfiguracji dwóch sektorów na wewnętrznych węzłach.
- Łączny rozmiar przestrzeni: 6144.

Agent sprawdza te liczby wprost.

Stany terminali są ustalone w danym eksperymencie. Dzięki symetriom można analizować cztery reprezentatywne przypadki, po niezależnej kontroli równoważności pozostałych.

## 9.2. Hamiltonian

\[
H=
H_{\mathrm{matter}}
+H_{\mathrm{spin}}
+H_{\mathrm{graph}}.
\]

Część diagonalna:

\[
H_{\mathrm{matter}}|G,s,t\rangle
=
U_G(s,t)|G,s,t\rangle.
\]

Energia \(U_G\) pochodzi z MG2-02.

Część kinetyczna materii:

\[
H_{\mathrm{spin}}=
-h_s\sum_i\sigma_i^x
-h_t\sum_i\tau_i^x.
\]

Domyślnie:

\[
h_s=0{,}5,\quad h_t=1.
\]

Część grafowa łączy realizacje D z realizacjami T poprzez lokalną zmianę połączeń w obrębie gadgetu:

\[
H_{\mathrm{graph}}
=
-\frac{\Gamma}{12}
\sum_{G_D,G_T}
\left(
|G_D\rangle\langle G_T|
+
|G_T\rangle\langle G_D|
\right)\otimes I.
\]

Parametry:

\[
\Gamma\in\{0,0{,}25,1\}.
\]

Macierz musi być hermitowska i niezmienna przy odpowiednich permutacjach etykiet. Ponieważ przestrzeń jest mała, agent bada pełny etykietowany model.

Przestrzeń dostępnych stanów jest ograniczona do lokalnego gadgetu. Nie reprezentuje wszystkich grafów fundamentalnego świata.

## 9.3. Kontrola rzeczywistej koherencji

Definiujemy rozkład klasyczny:

\[
\pi_i\propto e^{-\beta U_i}.
\]

Porównujemy dwa stany:

\[
\rho_{\mathrm{mixed}}=\operatorname{diag}(\pi_i),
\]

\[
|\psi_{\mathrm{coherent}}\rangle
=\sum_i\sqrt{\pi_i}|i\rangle.
\]

Mają identyczne początkowe prawdopodobieństwa pomiaru w bazie grafu i materii.

Ewolucja:

\[
|\psi(\tau)\rangle=e^{-iH\tau}|\psi(0)\rangle.
\]

\(\tau\) jest arbitralnym parametrem tej ewolucji.

Punkty:

\[
\tau=0,\ 0{,}25,\ 0{,}5,\ 1,\ 2,\ 4,\ 8.
\]

Dla mieszanego stanu stosujemy niskokosztowy estymator śladu z 32 niezależnych wektorów losowej fazy. Podział 16+16 pozwala oszacować wrażliwość. Przy niewystarczającej precyzji pojedyncze prerejestrowane rozszerzenie do 128 prób. W małym kontrolnym przypadku \(h_s=h_t=0\) wynik porównujemy z dokładną ewolucją bloków.

Mierzymy:

- Prawdopodobieństwo grafu D i T.
- Zmiany oczekiwanej energii.
- Normę.
- Entropię zredukowanego stanu grafu dla stanów czystych.
- Korelację między grafem i stanem materii.
- Czasową różnicę między przygotowaniem koherentnym a mieszanym.

### Kontrole

- Przy \(\Gamma=0\) prawdopodobieństwo odpowiednich klas grafu musi pozostać stałe.
- Norma stanu i oczekiwana energia pod stałym Hamiltonianem muszą być zachowane.
- Dwie niezależne metody rozwiązania przypadku małego muszą dać zgodność.
- Residual eigensolvera nie większy niż \(10^{-8}\).
- Błąd hermitowskości nie większy niż \(10^{-11}\).

## 9.4. Interferencja z nieusuwalnym znakiem

Dodatkowy wariant amplitud zmiany grafu:

\[
H'_{\mathrm{graph}}\propto-\Gamma\prod_{i=1}^{4}s_i.
\]

Odwrócenie jednego spinu zmienia znak amplitudy zmiany grafu.

Agent wskazuje zamknięty cykl w przestrzeni konfiguracji, w którym iloczyn znaków jest ujemny. Sprawdza, czy odróżnia to model od diagonalnej zmiany fazy bazy.

Kontrola:

- Jawnie zdefiniować diagonalny operator unitarny \(W\).
- Porównać \(H\) z \(WHW^\dagger\).
- Przekształcić także stan początkowy.
- Zweryfikować zgodność widm i właściwych prawdopodobieństw.

Pozwala to odróżnić fizycznie istotną strukturę interferencji w modelu od zmiany konwencji znaków.

## 9.5. Decyzja

Pakiet ustala, czy amplitudy koherentne mają znaczenie dla lokalnej organizacji relacji ponad klasyczne wagi statystyczne.

Nawet pozytywny wynik dotyczy małego układu. Przejście do dużej emergentnej geometrii wymaga odrębnego mechanizmu skalowania koherentnej dynamiki.

Istniejące prace Quantum Graphity są obowiązkowym odniesieniem dla interpretacji modelu, szczególnie w zakresie przestrzeni stanów grafowych i sprzężenia materii. [Quantum Graphity](https://arxiv.org/abs/0801.0861), [Statistical Mechanics of Graphity Models](https://arxiv.org/abs/0805.2283).

---


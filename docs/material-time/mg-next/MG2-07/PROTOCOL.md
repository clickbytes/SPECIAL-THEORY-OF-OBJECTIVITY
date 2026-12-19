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

# 12. MG2-07 — czy dwa sektory uzyskują wspólną strukturę propagacji?

**Agenci A i C. Priorytet: 10/10.**

To najważniejszy etap po uzyskaniu wiarygodnego modelu geometrycznego i poprawnej dynamiki.

## 12.1. Punkt wyjścia

Dla stałego grafu i \(\lambda=0\):

\[
\omega_{s,j}^2=J_s\lambda_j,
\]

\[
\omega_{t,j}^2=J_t\lambda_j.
\]

Stosunek mikroskopowych współczynników częstotliwości wynosi:

\[
\sqrt{J_t/J_s}=2.
\]

Jest to dokładna kontrola, która musi zostać odtworzona.

## 12.2. Niezależne pobudzenia

Przygotowujemy osobno lokalne zaburzenie sektora \(s\) i sektora \(t\).

Mierzymy macierz odpowiedzi:

\[
R(\tau,r)=
\begin{pmatrix}
R_{ss}&R_{st}\\
R_{ts}&R_{tt}
\end{pmatrix}.
\]

Zewnętrzne pobudzenie służy wyłącznie jako kontrolowane wejście eksperymentu numerycznego. Geometria relacji pozostaje generowana przez ściśle określoną regułę.

Dla nieliniowego modelu odpowiedź wyznaczamy poprzez porównanie dwóch trajektorii:

- Trajektorii referencyjnej.
- Trajektorii z małym, z góry ustalonym zaburzeniem.

Amplitudy:

```text
10^-4 oraz 5×10^-5
```

Zgodność wyników obu amplitud jest kontrolą liniowej odpowiedzi.

## 12.3. Dane o propagacji

Dla ustalonej odległości grafowej:

\[
r=2,4,8,16,32,\ldots
\]

mierzymy czas charakterystycznego dotarcia zaburzenia, kwantyle jego rozkładu oraz zmiany częstotliwości modów.

Progi odpowiedzi:

```text
1%, 5%, 10%
```

łącznego znormalizowanego sygnału różnicowego poza badaną kulą.

Raportujemy zależność od progu. Sygnały poniżej rozdzielczości numerycznej nie stanowią dowodu propagacji.

Dla zmieniającego się grafu zapisujemy zarówno początkową odległość, jak i historię zmian połączeń. Rozróżniamy ścieżki dostępne kolejnym zdarzeniom od odległości na jednej zamrożonej strukturze.

## 12.4. Wykładnik dynamiczny

Korzystamy z niezależnie zmierzonej średniej odległości przestrzennej \(L_N\):

\[
\omega_{a,N}\propto L_N^{-z_a}.
\]

Dopasowujemy \(z_s\) i \(z_t\) osobno.

Nie definiujemy liczby falowej poprzez \(\sqrt{\lambda_j}\), aby automatycznie uzyskać liniową dyspersję narzuconą przez operator harmoniczny.

Weryfikacja obejmuje:

- Trzy ostatnie użyteczne rozmiary.
- Co najmniej trzy niezależne historie.
- Kompletny projektor niskich modów.
- Niezależne pobudzenia obu sektorów.
- Niepewność dopasowania i rozmiaru.
- Stabilność względem kroku integracji.
- Stabilność względem amplitudy zaburzenia.

W przypadku braku rozdzielczości niskiej częstotliwości oznaczamy wynik jako niedostępny. Długość obserwacji musi obejmować co najmniej osiem okresów mierzonego modu.

## 12.5. Bramka G3

Kandydat na wspólne niskoenergetyczne skalowanie przechodzi ekran wyłącznie wtedy, gdy:

\[
|z_s-1|\leq0{,}1,
\]

\[
|z_t-1|\leq0{,}1,
\]

a różnica niezależnie zmierzonych charakterystycznych współczynników propagacji wynosi najwyżej 10% w największym zweryfikowanym układzie i maleje wraz ze wzrostem skali.

Ponadto oba sektory muszą zachować niezależne wzbudzenia niskoenergetyczne.

Nie zaliczamy przypadku, w którym oddziaływanie pozostawia jeden wspólny bezmasowy mod i usuwa drugi z badanego przedziału energetycznego.

Wymagana jest kontrola przez zmianę różnicy parametrów mikroskopowych, np. z \(J_t=4\) na \(J_t=3\), w osobno zamrożonym przypadku wrażliwości.

Jeśli wspólne skalowanie występuje tylko dla jednej wartości parametrów lub znika po perturbacji, klasyfikujemy je jako dostrojenie w danym modelu.

Przejście G3 umożliwia rozpoczęcie testów Lorentza. Nie zamyka jeszcze kwestii symetrii.

---


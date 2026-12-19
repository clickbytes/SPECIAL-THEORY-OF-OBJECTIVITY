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

# 7. MG2-02 — matematyczny mechanizm sprzężenia materii z relacjami

**Agent B. Priorytet: 10/10.**

Agent definiuje i dokładnie rozwiązuje lokalny model przed przejściem do wielkich symulacji.

## 7.1. Minimalny stan materii

Każdy węzeł posiada dwa niezależne stopnie swobody:

\[
s_i,t_i\in\{-1,+1\}.
\]

Interpretujemy je jako dwa sektory modelowej materii.

Energia krawędzi:

\[
U_{ij}=
\frac{J_s}{2}(s_i-s_j)^2+
\frac{J_t}{2}(t_i-t_j)^2+
\frac{\lambda}{16}(s_i-s_j)^2(t_i-t_j)^2.
\]

Ustalamy:

\[
J_s=1,\qquad J_t=4.
\]

Sektory mają różne parametry mikroskopowe.

Interakcja \(\lambda\) sprzęga występowanie różnic stanów obu sektorów na krawędzi. Zachowuje odwrócenie wszystkich spinów w każdym sektorze.

Warianty:

\[
\lambda\in\{0,1\},
\]

\[
\beta\in\{0,0{,}5,1\}.
\]

Główny model:

\[
\beta=0{,}5,\quad \lambda=1.
\]

Pozostałe wartości są kontrolą wrażliwości oraz przypadków granicznych.

## 7.2. Lokalne sprzężenie przy wzroście grafu

Przy zastąpieniu krawędzi \(a-b\) zachowujemy stan jej dwóch terminali.

Nowe cztery węzły mają łącznie:

\[
4^4=256
\]

możliwych konfiguracji obu sektorów.

Dla każdego gadgetu \(X\in\{D,T\}\):

\[
Z_X(s_a,t_a,s_b,t_b)
=
\sum_{\mathbf s,\mathbf t}
e^{-\beta U_X}.
\]

Gdzie \(U_X\) jest sumą energii jego sześciu krawędzi.

Przy równym prawdopodobieństwie apriorycznym obu gadgetów:

\[
P(X\mid\text{stan terminali})
=
\frac{Z_X}{Z_D+Z_T}.
\]

Następnie stan nowych węzłów losujemy z warunkowego rozkładu:

\[
P(\mathbf s,\mathbf t\mid X,\text{terminal})
=
\frac{e^{-\beta U_X}}{Z_X}.
\]

Wartość energii usuniętej starej krawędzi jest jednakowa dla obu alternatyw, więc nie zmienia względnego prawdopodobieństwa ich wyboru.

W tym modelu:

- Graf wpływa na oddziaływania pomiędzy stanami materii.
- Stany materii wpływają na wybór nowej topologii.

Jest to jawne sprzężenie zwrotne.

## 7.3. Dokładne kontrole

Agent enumeruje wszystkie konfiguracje wewnętrzne dla wszystkich 16 stanów terminali i wszystkich ustalonych parametrów.

Musi sprawdzić:

- Normalizację rozkładów z błędem nie większym niż \(10^{-12}\).
- Niezmienność przy zmianie nazw węzłów.
- Odwrócenie wszystkich spinów każdego sektora.
- Zamianę terminali.
- \(P(D)=P(T)=1/2\) przy \(\beta=0\).
- Dokładną faktoryzację funkcji podziału sektorów przy \(\lambda=0\), w granicach względnego błędu \(10^{-10}\).

Obowiązkowo zapisuje wszystkie wartości \(Z_D,Z_T\) oraz:

\[
\log\frac{P(D)}{P(T)}=\log Z_D-\log Z_T.
\]

## 7.4. Alternatywny model analityczny — ciągłe pola Gaussa

Dodatkowa kontrola polega na zastosowaniu dwóch ciągłych pól \(\phi_i\in\mathbb R^2\) z energią:

\[
U_X=
\frac12\sum_{(i,j)\in E_X}
(\phi_i-\phi_j)^T K(\phi_i-\phi_j),
\]

\[
K=\begin{pmatrix}1&0\\0&4\end{pmatrix}.
\]

Terminale są ustalone. Wewnętrzne pola całkujemy dokładnie.

Dla gadgetów D i T agent weryfikuje przez Schur complement:

- Rezystancje terminalne \(R_D=3\), \(R_T=2\).
- Wyznaczniki wewnętrznych macierzy Dirichleta odpowiednio 12 i 6.

Przewidywana relacja dla jednostkowej \(\beta\):

\[
\log\frac{Z_D}{Z_T}
=
-\log 2+
\frac{(\phi_a-\phi_b)^T K(\phi_a-\phi_b)}{12}.
\]

Dla ogólnej dodatniej \(\beta\) drugi składnik otrzymuje czynnik \(\beta\).

Agent ma tę relację niezależnie sprawdzić, a nie przyjmować bez kontroli.

Jej znaczenie: wybór lokalnej topologii może zależeć od różnicy stanów materii. Jednocześnie preferencja energetyczna i wkład entropowy mogą konkurować.

### Wynik pakietu

Gotowy moduł dokładnych lokalnych funkcji podziału, zapis wszystkich przypadków i weryfikacja dwóch matematycznych reprezentacji.

Ten pakiet nie wymaga założenia dużej geometrii.

---


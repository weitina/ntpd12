# Politechnika Bydgoska im. Jana i Jędrzeja Śniadeckich
Wydział Telekomunikacji,  
Informatyki i Elektrotechniki  
Nowoczesne Technologie Przetwarzania Danych  
Laboratorium 12  
Temat: Business Intelligence - wizualizacja i analiza danych w narzędziu Metabase


## Cel ćwiczenia

Celem ćwiczenia jest praktyczne poznanie procesu Business Intelligence (BI); załadowanie wcześniej przetworzonych danych do bazy analitycznej; podłączenie narzędzia BI (Metabase) do bazy danych; tworzenie zapytań, wykresów i interaktywnego dashboardu; definiowanie wskaźników (KPI) oraz przygotowanie wyników w formie raportu. Laboratorium pokazuje, jak dane przetworzone we wcześniejszych ćwiczeniach (np. w Apache Spark) zamienić w czytelną informację dla odbiorcy biznesowego.

## Materiały

https://www.metabase.com/docs/latest/  
https://www.metabase.com/learn/  
https://www.postgresql.org/docs/  
https://docs.docker.com/  
https://superset.apache.org/docs/intro

## Zadanie 1: Przygotowanie środowiska

- Upewnij się, że masz zainstalowany Docker oraz Docker Compose.

- Uruchom dwa kontenery: bazę danych PostgreSQL (hurtownia danych analitycznych) oraz narzędzie BI Metabase.

- Sprawdź, czy interfejs Metabase jest dostępny w przeglądarce pod adresem `http://localhost:3000` i utwórz konto administratora.

- W sprawozdaniu podaj wersje użytych obrazów oraz sposób uruchomienia środowiska.

Przykład startowy (`docker-compose.yml`):

```yaml
services:
  postgres:
    image: postgres:16
    environment:
      POSTGRES_USER: bi
      POSTGRES_PASSWORD: bi
      POSTGRES_DB: ntpd
    ports:
      - "5432:5432"
    volumes:
      - pgdata:/var/lib/postgresql/data

  metabase:
    image: metabase/metabase:latest
    ports:
      - "3000:3000"
    depends_on:
      - postgres

volumes:
  pgdata:
```

Uruchomienie:

```bash
docker compose up -d
```

## Przygotowanie środowiska

W pierwszym zadaniu przygotowałam środowisko do pracy z narzędziem Business Intelligence. Utworzyłam plik `docker-compose.yml`, w którym zdefiniowałam dwa kontenery: bazę danych PostgreSQL oraz aplikację Metabase. Następnie uruchomiłam środowisko za pomocą polecenia `docker compose up -d`.

Po uruchomieniu sprawdziłam działające kontenery poleceniem `docker ps`. Na podstawie wyniku potwierdziłam, że kontener `ntpd_postgres` z obrazem `postgres:16` oraz kontener `ntpd_metabase` z obrazem `metabase/metabase:latest` działają poprawnie. PostgreSQL został udostępniony na porcie `5432`, a Metabase na porcie `3000`.
![img.png](img.png)
Na końcu sprawdziłam dostępność interfejsu Metabase w przeglądarce pod adresem `http://localhost:3000`.
![img_1.png](img_1.png)
![img_2.png](img_2.png)

## Zadanie 2: Załadowanie danych do bazy analitycznej

- Przygotuj dane wejściowe. Najlepiej wykorzystaj dane przetworzone w poprzednich laboratoriach (np. wynik agregacji ze Spark z LAB09-LAB11) albo zbiór transakcji o polach: czas zdarzenia, identyfikator użytkownika, kategoria, wartość, status.

- Załaduj dane do bazy PostgreSQL do tabeli (np. `transactions`).

- W Metabase dodaj połączenie do bazy danych (typ: PostgreSQL, host: `postgres` lub `localhost`, port: `5432`, baza: `ntpd`).

- Sprawdź w Metabase, że tabela jest widoczna i można przejrzeć jej zawartość.

Przykład załadowania danych (Python):

```python
import pandas as pd
from sqlalchemy import create_engine

engine = create_engine("postgresql+psycopg2://bi:bi@localhost:5432/ntpd")

df = pd.read_csv("data/transactions.csv")
df.to_sql("transactions", engine, if_exists="replace", index=False)

print("Załadowano wierszy:", len(df))
```

Przykładowy format rekordu:

```csv
event_time,user_id,category,amount,status
2026-05-01 10:00:00,u001,books,39.99,paid
```
## Załadowanie danych do bazy analitycznej

W drugim zadaniu przygotowałam dane wejściowe w postaci przykładowych transakcji. Utworzyłam skrypt `load_data.py`, który wygenerował dane zawierające czas zdarzenia, identyfikator użytkownika, kategorię produktu, wartość transakcji oraz status płatności.

Następnie dane zostały zapisane do pliku `data/transactions.csv`. Po utworzeniu pliku CSV połączyłam się z bazą PostgreSQL uruchomioną w kontenerze Docker i załadowałam dane do tabeli `transactions` w bazie `ntpd`.

Na końcu sprawdziłam wynik działania skryptu w terminalu. Program potwierdził, że dane zostały poprawnie załadowane do tabeli `transactions`, a liczba załadowanych wierszy wyniosła 100.
![img_3.png](img_3.png)

## Zadanie 3: Pierwsze pytania (questions) i wykresy

- Utwórz w Metabase co najmniej trzy pytania (`questions`):

  - jedno zbudowane wizualnym kreatorem zapytań (bez pisania SQL);
  - jedno z agregacją według kategorii (np. liczba zdarzeń i suma wartości);
  - jedno zapisane jako zapytanie SQL.

- Dla każdego pytania wybierz odpowiedni typ wizualizacji: tabela, wykres słupkowy, liniowy albo kołowy.

- W sprawozdaniu wyjaśnij, dlaczego dany typ wykresu pasuje do danego pytania.

Przykład pytania SQL:

```sql
SELECT category,
       COUNT(*)   AS events,
       SUM(amount) AS revenue
FROM transactions
WHERE status = 'paid'
GROUP BY category
ORDER BY revenue DESC;
```

## Pierwsze pytania i wykresy

W trzecim zadaniu utworzyłam w Metabase trzy pytania na podstawie tabeli `transactions`.

Pierwsze pytanie przygotowałam za pomocą wizualnego kreatora zapytań, bez pisania kodu SQL. Wybrałam tabelę `transactions` i wyświetliłam jej zawartość w formie tabeli. Taki widok pozwala szybko sprawdzić, jakie dane znajdują się w bazie.
![img_4.png](img_4.png)
Drugie pytanie również utworzyłam za pomocą kreatora Metabase. Wykonałam agregację polegającą na obliczeniu sumy wartości `amount` dla każdej kategorii `category`. Wynik przedstawiłam jako wykres słupkowy, ponieważ taki typ wykresu dobrze nadaje się do porównywania wartości między kategoriami.
![img_5.png](img_5.png)
Trzecie pytanie przygotowałam jako zapytanie SQL. Zapytanie oblicza liczbę opłaconych transakcji oraz sumę przychodu dla każdej kategorii. Wynik został posortowany malejąco według przychodu, dzięki czemu można łatwo wskazać kategorie generujące największą sprzedaż.
Zapytanie sql:
![img_7.png](img_7.png)
![img_6.png](img_6.png)

## Zadanie 4: Budowa dashboardu

- Utwórz dashboard i umieść na nim minimum cztery karty (wcześniej przygotowane pytania).

- Dodaj co najmniej jeden filtr dashboardu (parametr), np. zakres dat, kategorię albo status, i połącz go z kartami.

- Sprawdź interaktywność: zmiana filtra powinna aktualizować wszystkie powiązane karty.

- W sprawozdaniu dołącz zrzut ekranu gotowego dashboardu.

Wskazówka: dobry dashboard zaczyna się od najważniejszych wskaźników na górze (np. łączna sprzedaż, liczba zamówień), a dopiero niżej znajdują się wykresy szczegółowe.

Na maksymalną ocenę 5 dodaj parametr czasu i pokaż analizę trendu sprzedaży w czasie (wykres liniowy z grupowaniem po dniu lub tygodniu).

Dodałam czwarte pytanie, ponieważ w poprzednim zadaniu przygotowałam trzy pytania. Nowa karta przedstawia trend sprzedaży w czasie i spełnia dodatkowe kryterium na ocenę 5
![img_8.png](img_8.png)

Poniżej znajduje się dashboard z czterema kartami.
![img_9.png](img_9.png)

Poniżej pokazałam działanie filtra po wybraniu kategorii `books`.
![img_10.png](img_10.png)

## Różnice:

### Różnica między przetwarzaniem danych a warstwą Business Intelligence

Przetwarzanie danych polega na przygotowaniu danych do dalszej analizy. Na tym etapie dane mogą być pobierane z różnych źródeł, czyszczone, filtrowane, łączone, agregowane oraz zapisywane w odpowiedniej strukturze, np. w bazie danych lub hurtowni danych. Celem przetwarzania danych jest uzyskanie poprawnych, uporządkowanych i gotowych do wykorzystania informacji.

Warstwa Business Intelligence służy natomiast do prezentacji i analizy przygotowanych danych. W tej warstwie dane są przedstawiane w formie tabel, wykresów, dashboardów oraz wskaźników KPI. BI pomaga użytkownikowi końcowemu szybciej zrozumieć dane i podejmować decyzje biznesowe na ich podstawie.
### Różnica między dashboardem a raportem statycznym

Dashboard jest interaktywnym widokiem danych, który może zawierać wiele kart, wykresów, tabel i filtrów. Użytkownik może zmieniać parametry, np. kategorię lub zakres dat, a dane na dashboardzie aktualizują się automatycznie. Dashboard dobrze sprawdza się do bieżącej analizy danych i szybkiego monitorowania najważniejszych informacji.

Raport statyczny jest gotowym dokumentem lub zestawieniem przygotowanym dla konkretnego momentu w czasie. Najczęściej nie pozwala na interaktywne filtrowanie danych. Taki raport można zapisać np. jako plik PDF, dokument tekstowy albo prezentację. Raport statyczny dobrze sprawdza się jako podsumowanie wyników, ale jest mniej elastyczny niż dashboard.

### KPI — definicja i przykłady

KPI - Key Performance Indicator, oznacza kluczowy wskaźnik efektywności. Jest to konkretna miara, która pozwala ocenić, czy dany proces, działanie lub obszar biznesowy osiąga założone cele. KPI powinien być jasno zdefiniowany, mierzalny i możliwy do regularnego monitorowania.

Wskaźniki KPI są ważne w Business Intelligence, ponieważ pozwalają szybko ocenić stan danych bez konieczności analizowania całej tabeli rekordów. Dzięki KPI można np. sprawdzić łączny przychód, liczbę transakcji, średnią wartość zamówienia albo udział transakcji zakończonych płatnością.

Przykłady KPI dla moich danych transakcyjnych:

- Łączny przychód - suma wartości wszystkich opłaconych transakcji.
- Liczba transakcji - liczba wszystkich zarejestrowanych zdarzeń lub zamówień.
- Średnia wartość transakcji - średnia kwota pojedynczej transakcji.
- Udział transakcji opłaconych - procent transakcji ze statusem `paid` w stosunku do wszystkich transakcji.
- Przychód według kategorii - suma przychodów podzielona według kategorii produktów.
- Liczba anulowanych transakcji - liczba transakcji ze statusem `cancelled`.

W moim projekcie przykładowymi KPI mogą być łączny przychód, liczba transakcji oraz przychód według kategorii. Te wskaźniki pozwalają ocenić, które kategorie generują największą sprzedaż oraz jak zmienia się sprzedaż w czasie.

## Zadanie 5: Wskaźniki, analiza i udostępnianie wyników

- Zdefiniuj minimum dwa wskaźniki biznesowe (KPI), np. łączny przychód, średnia wartość transakcji, udział transakcji opłaconych.

- Przygotuj analizę odpowiadającą na konkretne pytanie biznesowe, np. "które kategorie generują największy przychód?" albo "jak zmienia się sprzedaż w czasie?".

- Pokaż sposób udostępnienia wyników: zapisanie pytania w kolekcji, eksport danych do CSV albo udostępnienie dashboardu (link publiczny lub subskrypcja).

- W sprawozdaniu opisz różnice między:

  - przetwarzaniem danych a warstwą Business Intelligence;
  - dashboardem a raportem statycznym;
  - zapytaniem ad-hoc a zdefiniowanym wskaźnikiem.

Na maksymalną ocenę 5 porównaj Metabase z innym narzędziem BI (np. Apache Superset, Power BI albo Grafana) i opisz, kiedy które rozwiązanie jest wygodniejsze.

UWAGA: Rozwiązanie zadania należy przesłać w aplikacji Teams. Rozwiązaniem może być link do repozytorium GitHub/GitLab zawierającego kod źródłowy (pliki `docker-compose.yml`, skrypt ładujący dane, ewentualne dane przykładowe) oraz plik `README.md`. Plik `README.md` będzie traktowany jako sprawozdanie: należy w nim opisać sposób uruchomienia projektu, odpowiedzieć na pytania z zadań, a także dodać zrzuty ekranu z wykonania ćwiczeń (połączenie z bazą, pytania, dashboard).

W ramach zadania zdefiniowałam trzy wskaźniki KPI: łączny przychód, średnią wartość transakcji oraz udział transakcji opłaconych. Każdy wskaźnik został przygotowany jako osobne pytanie SQL w Metabase i zapisany w kolekcji `lab12`.

KPI - Łączny przychód
![img_11.png](img_11.png)
KPI - Średnia wartość transakcji
![img_12.png](img_12.png)
KPI - Udział transakcji opłaconych
![img_13.png](img_13.png)

### Analiza biznesowa

W ramach analizy biznesowej odpowiedziałam na pytanie, które kategorie generują największy przychód. Do analizy wykorzystałam wykres słupkowy przedstawiający sumę wartości transakcji w podziale na kategorie.
![img_14.png](img_14.png)
Na podstawie wykresu zauważyłam, że największy przychód wygenerowała kategoria `books`. Drugą kategorią o wysokim przychodzie była `electronics`. Najniższy przychód był widoczny dla kategorii `beauty`.

Taka analiza pozwala szybko określić, które grupy produktów są najbardziej wartościowe z punktu widzenia sprzedaży. Na jej podstawie można zdecydować, które kategorie warto promować lub dokładniej monitorować.

### Udostępnianie wyników

Wyniki analizy zapisałam w kolekcji `lab12` w Metabase. W kolekcji znajdują się przygotowane pytania KPI oraz dashboard sprzedaży. Dzięki zapisaniu wyników w kolekcji można łatwo wrócić do przygotowanych analiz, uporządkować je w jednym miejscu oraz udostępnić je innym użytkownikom Metabase.
![img_16.png](img_16.png)
# Analiza danych o krajach świata

Projekt realizuje pełny pipeline przetwarzania danych:

**API → DataFrame → SQLite → SQL → wizualizacja**

Dane są pobierane z publicznego API REST Countries.

## Źródło danych

REST Countries API:

https://restcountries.com/

API nie wymaga klucza dostępu.

## Cel projektu

Celem projektu jest pobranie danych o krajach świata, przetworzenie ich w Pythonie, zapisanie do bazy SQLite, wykonanie analiz SQL oraz przygotowanie wizualizacji.

## Zakres danych

Z API pobierane są następujące informacje:

- nazwa kraju,
- stolica,
- region,
- subregion,
- populacja,
- powierzchnia,
- waluta.

## Struktura projektu

```text
analiza-krajow-swiata/
├── main.py
├── requirements.txt
├── README.md
└── .gitignore
```

Po uruchomieniu programu zostaną dodatkowo wygenerowane pliki:

```text
kraje_swiata.db
populacja_regionow.png
```

## Wymagania

Projekt wymaga Pythona 3 oraz bibliotek zapisanych w pliku `requirements.txt`.

Instalacja zależności:

```bash
pip install -r requirements.txt
```

## Uruchomienie programu

```bash
python main.py
```

## Co robi program?

Program wykonuje następujące kroki:

1. Pobiera dane o wszystkich krajach z API REST Countries.
2. Tworzy obiekt `DataFrame` z kolumnami:
   - `nazwa`,
   - `stolica`,
   - `region`,
   - `subregion`,
   - `populacja`,
   - `powierzchnia`,
   - `waluta`.
3. Wyświetla:
   - `head()`,
   - `shape`,
   - `dtypes`.
4. Zapisuje dane do bazy SQLite `kraje_swiata.db` jako tabela `kraje`.
5. Wykonuje zapytania SQL:
   - łączna populacja świata,
   - 10 krajów z największą populacją,
   - liczba krajów w każdym regionie i średnia populacja,
   - kraje o powierzchni większej niż Polska,
   - kraj o najwyższej gęstości zaludnienia.
6. Tworzy wykres słupkowy łącznej populacji według regionu.
7. Zapisuje wykres jako plik `populacja_regionow.png`.

## Przykładowe zapytania SQL

Łączna populacja świata:

```sql
SELECT 
    SUM(populacja) AS laczna_populacja_swiata
FROM kraje;
```

10 krajów z największą populacją:

```sql
SELECT 
    nazwa,
    populacja
FROM kraje
ORDER BY populacja DESC
LIMIT 10;
```

Liczba krajów i średnia populacja według regionu:

```sql
SELECT 
    region,
    COUNT(*) AS liczba_krajow,
    AVG(populacja) AS srednia_populacja
FROM kraje
GROUP BY region
ORDER BY liczba_krajow DESC;
```

Kraje większe powierzchniowo niż Polska:

```sql
SELECT 
    nazwa,
    powierzchnia
FROM kraje
WHERE powierzchnia > 312679
ORDER BY powierzchnia DESC;
```

Kraj o najwyższej gęstości zaludnienia:

```sql
SELECT 
    nazwa,
    populacja,
    powierzchnia,
    populacja / powierzchnia AS gestosc_zaludnienia
FROM kraje
WHERE powierzchnia > 0
ORDER BY gestosc_zaludnienia DESC
LIMIT 1;
```

## Autor

Albert Śliwiński

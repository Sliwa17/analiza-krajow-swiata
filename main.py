import requests
import pandas as pd
import sqlite3
import matplotlib.pyplot as plt


def get_capital(capital_list):
    """
    Zwraca pierwszą stolicę kraju.
    Pole 'capital' w API REST Countries jest listą.
    """
    if capital_list and isinstance(capital_list, list):
        return capital_list[0]
    return None


def get_currency(currencies_dict):
    """
    Zwraca kod pierwszej waluty kraju.
    Pole 'currencies' jest słownikiem, którego kluczem jest kod waluty,
    np. PLN, EUR, USD.
    """
    if currencies_dict and isinstance(currencies_dict, dict):
        return list(currencies_dict.keys())[0]
    return None


def fetch_countries_data():
    """
    Pobiera dane o wszystkich krajach z API REST Countries.
    """
    url = "https://restcountries.com/v3.1/all"
    response = requests.get(url, timeout=30)
    response.raise_for_status()
    return response.json()


def create_dataframe(data):
    """
    Przetwarza dane JSON z API do obiektu DataFrame.
    """
    countries = []

    for country in data:
        countries.append({
            "nazwa": country.get("name", {}).get("common"),
            "stolica": get_capital(country.get("capital")),
            "region": country.get("region"),
            "subregion": country.get("subregion"),
            "populacja": country.get("population"),
            "powierzchnia": country.get("area"),
            "waluta": get_currency(country.get("currencies"))
        })

    return pd.DataFrame(countries)


def save_to_sqlite(df, database_name="kraje_swiata.db"):
    """
    Zapisuje DataFrame do bazy SQLite jako tabelę 'kraje'.
    """
    conn = sqlite3.connect(database_name)
    df.to_sql("kraje", conn, if_exists="replace", index=False)
    return conn


def run_sql_analysis(conn):
    """
    Wykonuje zapytania SQL wymagane w zadaniu.
    """
    query_total_population = """
    SELECT 
        SUM(populacja) AS laczna_populacja_swiata
    FROM kraje;
    """

    query_top_10_population = """
    SELECT 
        nazwa,
        populacja
    FROM kraje
    ORDER BY populacja DESC
    LIMIT 10;
    """

    query_region_stats = """
    SELECT 
        region,
        COUNT(*) AS liczba_krajow,
        AVG(populacja) AS srednia_populacja
    FROM kraje
    GROUP BY region
    ORDER BY liczba_krajow DESC;
    """

    query_larger_than_poland = """
    SELECT 
        nazwa,
        powierzchnia
    FROM kraje
    WHERE powierzchnia > 312679
    ORDER BY powierzchnia DESC;
    """

    query_highest_density = """
    SELECT 
        nazwa,
        populacja,
        powierzchnia,
        populacja / powierzchnia AS gestosc_zaludnienia
    FROM kraje
    WHERE powierzchnia > 0
    ORDER BY gestosc_zaludnienia DESC
    LIMIT 1;
    """

    total_population = pd.read_sql_query(query_total_population, conn)
    top_10_population = pd.read_sql_query(query_top_10_population, conn)
    region_stats = pd.read_sql_query(query_region_stats, conn)
    larger_than_poland = pd.read_sql_query(query_larger_than_poland, conn)
    highest_density = pd.read_sql_query(query_highest_density, conn)

    print("\n1. Łączna populacja świata:")
    print(total_population)

    print("\n2. 10 krajów z największą populacją:")
    print(top_10_population)

    print("\n3. Liczba krajów w każdym regionie i średnia populacja:")
    print(region_stats)

    print("\n4. Kraje o powierzchni większej niż Polska:")
    print(larger_than_poland)

    print("\n5. Kraj o najwyższej gęstości zaludnienia:")
    print(highest_density)

    return {
        "total_population": total_population,
        "top_10_population": top_10_population,
        "region_stats": region_stats,
        "larger_than_poland": larger_than_poland,
        "highest_density": highest_density
    }


def create_population_chart(conn):
    """
    Tworzy i zapisuje wykres słupkowy pokazujący łączną populację każdego regionu.
    """
    query_population_by_region = """
    SELECT 
        region,
        SUM(populacja) AS laczna_populacja
    FROM kraje
    GROUP BY region
    ORDER BY laczna_populacja DESC;
    """

    population_by_region = pd.read_sql_query(query_population_by_region, conn)

    plt.figure(figsize=(10, 6))
    plt.bar(
        population_by_region["region"],
        population_by_region["laczna_populacja"]
    )

    plt.title("Łączna populacja według regionu")
    plt.xlabel("Region")
    plt.ylabel("Łączna populacja")
    plt.xticks(rotation=45)
    plt.tight_layout()

    plt.savefig("populacja_regionow.png")
    plt.show()


def main():
    """
    Główna funkcja programu:
    API -> DataFrame -> SQLite -> SQL -> wykres.
    """
    data = fetch_countries_data()
    df = create_dataframe(data)

    print("Pierwsze 5 wierszy DataFrame:")
    print(df.head())

    print("\nRozmiar DataFrame:")
    print(df.shape)

    print("\nTypy danych:")
    print(df.dtypes)

    conn = save_to_sqlite(df)

    print("\nDane zapisano do bazy SQLite w pliku kraje_swiata.db.")

    run_sql_analysis(conn)
    create_population_chart(conn)

    conn.close()


if __name__ == "__main__":
    main()

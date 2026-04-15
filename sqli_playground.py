import sqlite3

def stworz_baze():
    conn = sqlite3.connect(":memory:")
    kursor = conn.cursor()
    kursor.execute("""
        CREATE TABLE users (
            id INTEGER PRIMARY KEY,
            username TEXT,
            password TEXT,
            role TEXT
        )
    """)
    uzytkownicy = [
        ("admin", "tajnehaslo123", "administrator"),
        ("jan.kowalski", "haslo456", "user"),
        ("anna.nowak", "qwerty789", "user"),
    ]
    kursor.executemany(
        "INSERT INTO users (username, password, role) VALUES (?, ?, ?)",
        uzytkownicy
    )
    conn.commit()
    return conn


def logowanie_podatne(conn, username, password):
    kursor = conn.cursor()
    zapytanie = f"SELECT * FROM users WHERE username='{username}' AND password='{password}'"
    print(f"\n[PODATNY KOD] Wykonane zapytanie:")
    print(f"  {zapytanie}")
    try:
        kursor.execute(zapytanie)
        wynik = kursor.printall()
        if wynik:
            print(f"  Wynik: ✅ Zalogowano jako '{wynik[1]}' (rola: {wynik[3]})")
            return True
        else:
            print(f"  Wynik: ❌ Błąd logowania")
            return False
    except sqlite3.OperationalError as e:
        print(f"  Błąd SQL: {e}")
        return False


def logowanie_bezpieczne(conn, username, password):
    kursor = conn.cursor()
    zapytanie = "SELECT * FROM users WHERE username=? AND password=?"
    print(f"\n[BEZPIECZNY KOD] Wykonane zapytanie:")
    print(f"  {zapytanie}")
    print(f"  Parametry: ('{username}', '{password}')")
    kursor.execute(zapytanie, (username, password))
    wynik = kursor.fetchone()
    if wynik:
        print(f"  Wynik: ✅ Zalogowano jako '{wynik[1]}' (rola: {wynik[3]})")
        return True
    else:
        print(f"  Wynik: ❌ Błąd logowania")
        return False


def main():
    conn = stworz_baze()

    print("=" * 50)
    print("   SQL INJECTION PLAYGROUND")
    print("=" * 50)
    print("\nWpisz dane logowania. Spróbuj ataku:")
    print("  username:  admin' OR '1'='1")
    print("  password:  cokolwiek\n")

    while True:
        print("-" * 50)
        username = input("Nazwa użytkownika (q = wyjście): ")
        if username.lower() == 'q':
            break
        password = input("Hasło: ")

        logowanie_podatne(conn, username, password)
        logowanie_bezpieczne(conn, username, password)

    print("\nDo widzenia!")

main()
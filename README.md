# SQL Injection Playground

Interaktywne demo pokazujące jak działają ataki SQL Injection
i jak się przed nimi bronić.

## Co to jest SQL Injection

Jeden z najpopularniejszych ataków na aplikacje webowe (OWASP Top 10).
Polega na wpisaniu złośliwego kodu SQL do pola formularza -
jeśli aplikacja nie filtruje danych, atakujący może ominąć logowanie,
wyciągnąć całą bazę danych albo ją zniszczyć.

## Co pokazuje ten projekt

Dwie wersje funkcji logowania - podatna i bezpieczna - na tym samym
wejściu. Widać dokładnie jakie zapytanie SQL jest wykonywane i jaki
jest wynik.

Przetestowane scenariusze:
- Normalne logowanie (admin / tajnehaslo123)
- Ominięcie hasła: `admin' OR '1'='1`
- Wyciągnięcie wszystkich użytkowników: `' OR '1'='1' --`

## Różnica między podatnym a bezpiecznym kodem

| | Podatny | Bezpieczny |
|---|---|---|
| Metoda | Sklejanie stringów | Parametry (?) |
| Atak możliwy | Tak | Nie |
| Kod | `f"...{username}..."` | `"...?"` + `(username,)` |

## Jak uruchomić

```bash
python sqli_playground.py
```

Nie wymaga instalacji żadnych bibliotek - SQLite jest wbudowany w Pythona.

## Czego się nauczyłem

Zrozumiałem dlaczego SQL injection działa na poziomie zapytania,
nie tylko definicji. Parametryzowane zapytania rozwiązują problem
bo SQLite traktuje dane użytkownika jako dane - nigdy jako kod SQL.

# REST API – HWR Share

## Zweck der API

Die REST-API ermöglicht es, Angebotsdaten von HWR Share im JSON-Format abzurufen. Neben den Informationen zu den Angeboten werden auch die zugehörigen Bild-URLs bereitgestellt.

Sie stellt zwei GET-Endpunkte bereit:
- Abruf aller verfügbaren und reservierten Angebote
- Abruf eines einzelnen Angebots anhand seiner ID

## Authentifizierung

Beide API-Endpunkte sind nur für angemeldete Nutzer zugänglich.

Nicht angemeldete Nutzer erhalten eine JSON-Fehlermeldung mit dem HTTP-Statuscode 401.

## Endpunkte

### 1. Alle Angebote abrufen

- **URL:** `/api/listings/`
- **Methode:** GET
- **Erfolgsstatus:** 200 OK

Der Endpunkt liefert alle Angebote mit dem Status `available` oder `reserved` als JSON zurück. Zusätzlich enthält jedes Angebot ein Array mit den zugehörigen Bild-URLs (`image_urls`).

Beispielantwort:

```json
{
  "listings": [
    {
      "id": 1,
      "title": "CASIO FX-87 DE Taschenrechner",
      "description": "Gut erhaltener Taschenrechner",
      "type": "Tauschen",
      "status": "available",
      "condition": null,
      "campus": null,
      "image_urls": [
        "/static/uploads/taschenrechner.jpg"
      ]
    }
  ]
}

```
Das Feld `image_urls` enthält alle zum jeweiligen Angebot gehörenden Bild-URLs. Dadurch können die Bilder zusammen mit den Angebotsdaten über die API abgerufen und beispielsweise in einer anderen Anwendung dargestellt werden.

### 2. Einzelnes Angebot abrufen

- **URL:** `/api/listings/<listing_id>/`
- **Methode:** GET
- **Erfolgsstatus:** 200 OK
- **Fehlerstatus:** 401 Unauthorized und 404 Not Found

Der Endpunkt liefert ein einzelnes Angebot anhand seiner ID zurück. Auch hier werden die zugehörigen Bild-URLs im Array `image_urls` mitgeliefert.

### Fehlerantworten

| HTTP-Status | Bedeutung |
|---|---|
| 200 | Anfrage erfolgreich |
| 401 | Anmeldung erforderlich |
| 404 | Angebot nicht gefunden |

Beispiel für 401:

```json
{
  "error": "Anmeldung erforderlich."
}
```

Beispiel für 404:

```json
{
  "error": "Angebot nicht gefunden."
}
```

## Durchgeführte API-Tests

Die REST-API wurde manuell im Browser getestet. Dabei wurden sowohl erfolgreiche Anfragen als auch verschiedene Fehlerfälle überprüft.

| Testfall | API-Aufruf | HTTP-Status | Ergebnis |
|---|---|---|---|
| Alle Angebote abrufen (angemeldet) | `/api/listings/` | 200 OK | Erfolgreich |
| Einzelnes vorhandenes Angebot abrufen (angemeldet) | `/api/listings/1/` | 200 OK | Erfolgreich |
| Alle Angebote ohne Anmeldung abrufen | `/api/listings/` | 401 Unauthorized | Erfolgreich |
| Einzelnes Angebot ohne Anmeldung abrufen | `/api/listings/1/` | 401 Unauthorized | Erfolgreich |
| Nicht vorhandenes Angebot abrufen (angemeldet) | `/api/listings/999/` | 404 Not Found | Erfolgreich |

### Testergebnisse

Alle Tests wurden erfolgreich durchgeführt.

- Angemeldete Nutzer können alle Angebote und einzelne Angebote als JSON abrufen.
- Nicht angemeldete Nutzer erhalten eine JSON-Fehlermeldung mit dem Statuscode `401`.
- Wird eine nicht vorhandene Angebots-ID aufgerufen, gibt die API eine Fehlermeldung mit dem Statuscode `404` zurück.
- Die zugehörigen Bild-URLs werden zusammen mit den Angebotsdaten im JSON-Format ausgegeben.

Die HTTP-Statuscodes wurden zusätzlich im Flask-Terminal überprüft.

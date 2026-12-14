[← Documentation Home](README.md)

# Data Model

## Overview

In unserer Datenbank speichern wir alle wichtigen Informationen zu den Benutzern, Angeboten, Angebotsstauts, Kategorien, Bildpfaden, Merklisten, Konversationen und Nachrichten.

Bei HWR Share gibt es zwei Benutzergruppen: Studierende, die ihre nicht mehr benötigten Studienmaterialien verschenken oder tauschen möchten, und Studierende, die nach passenden Materialien suchen.

Da jeder Studierende sowohl Anbieter als auch Interessent sein kann, benötigen wir dafür keine getrennten Benutzertabellen. Beide werden in der User-Tabelle gespeichert. Über die Angebote, Merklisten, Konversationen und Nachrichten werden die Benutzer miteinander verbunden.

## Entity-Relationship Diagram

```mermaid
erDiagram
    direction TB

    User ||--o{ Listing : publishes
    Category ||--o{ Listing : classifies
    ListingStatus ||--o{ Listing : defines
    User ||--o{ Favorite : saves
    Listing ||--o{ Favorite : saved_in
    Listing ||--o{ ListingImage : has
    Listing ||--o{ Conversation : receives
    User ||--o{ Conversation : initiates
    Conversation ||--o{ Message : contains
    User ||--o{ Message : sends

    User {
        int user_id PK
        string first_name
        string last_name
        string email UK
        string password_hash
    }

    Category {
        int category_id PK
        string name
    }

    ListingStatus {
        int status_id PK
        string name UK
    }

    Listing {
        int listing_id PK
        int user_id FK
        int category_id FK
        string title
        text description
        string listing_type
        string desired_item
        int status_id FK
        string condition
        string campus
    }

    Favorite {
        int user_id PK, FK
        int listing_id PK, FK
    }

    ListingImage {
        int image_id PK
        int listing_id FK
        string image_url
    }

    Conversation {
        int conversation_id PK
        int listing_id FK
        int interested_user_id FK
        string request_status
    }

    Message {
        int message_id PK
        int conversation_id FK
        int sender_id FK
        text content
        datetime sent_at
        datetime read_at
    }

```

## Entities and Relationships

Bei HWR Share kann jeder Studierende sowohl Anbieter als auch Interessent sein. Ein Studierender kann zum Beispiel ein Lehrbuch verschenken und gleichzeitig nach einem Taschenrechner suchen. Deshalb werden beide Benutzergruppen in derselben Tabelle gespeichert.

In der Listing-Tabelle werden die Angebote der Studierenden gespeichert. Dabei können sie selbst entscheiden, ob sie ihre Materialien verschenken oder gegen etwas anderes tauschen möchten. Die Kategorien helfen dabei, die Angebote übersichtlich zu gestalten und passende Materialien schneller zu finden. Der Status eines Angebots wird in einer eigenen Tabelle gespeichert. Wird ein Angebot gelöscht, bleibt es in der Datenbank erhalten, wird aber nicht mehr auf der Angebotsübersicht angezeigt. Für die Angebotsbilder werden lediglich die Bildpfade in der Datenbank gespeichert.

Wenn Studierende ein interessantes Angebot entdecken, können sie es auf ihrer Merkliste speichern, um es später leichter wiederzufinden. Über die Favorite-Tabelle wird gespeichert, welcher Benutzer sich welches Angebot gemerkt hat.

Damit Anbieter und Interessenten miteinander in Kontakt treten können, gibt es Konversationen und Nachrichten. Jede Konversation gehört zu einem bestimmten Angebot. Über das Angebot lässt sich der Anbieter ermitteln, während der Interessent direkt mit der Konversation verbunden ist. So können beide beispielsweise offene Fragen klären oder besprechen, wann und wo die Übergabe stattfinden soll.

## Related Design Decisions

[Link to the Design Decisions that explain important choices in your data model, such as the representation of user roles, relationships between entities, or data integrity constraints. Keep the rationale in those documents rather than duplicating it here. Use relative links for referencing, like so:

- [01: How to access the database - SQL or SQLAlchemy](design-decisions/dd-01.md)

[**Important:** The documented data model, including related Design Decisions, must reflect your app's actual implementation.]
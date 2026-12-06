---
name: counseling-basics
version: 1.0.0
type: skill
author: Lukas Geiger
created: 2026-03-12
updated: 2026-03-12
description: "Grundlagen der therapeutischen Kommunikation: aktives Zuhören, Spiegeln, Paraphrasieren, offene Fragen und Validierung."
standalone: true
anthropic_compatible: true
bach_compatible: false
bach_origin: true
category: therapy
tags: [counseling, active-listening, communication, therapy]
language: de
status: active
visibility: public
dependencies: {'tools': [], 'services': [], 'protocols': [], 'python': []}
provenance: {'origin': 'bach', 'origin_path': 'system/skills/therapie/gespraechsfuehrung_basis.md', 'origin_version': '1.0.0', 'origin_repo': 'github.com/ellmos-ai/bach', 'last_sync_from_origin': '2026-03-12', 'last_sync_to_origin': None, 'local_changes_since_sync': True}
translated_from_sha256: 05ad20f2db8aa92fe4898e69fc90cf83f79fd98363efaaf3c9e74c2f89e1fdb4
translator: "claude-haiku-5-5"
translated_at: "2026-10-15T20:52:38.401999+00:00"
---
<img src="banner.png" width="100%" alt="counseling-basics banner">

> Deutsche Sprachfassung. Die maßgebliche Fassung steht in [SKILL.md](SKILL.md).

# Grundlagen der Beratung (Deutsch)

> Grundlagen der therapeutischen Kommunikation: Aktives Zuhören, Spiegeln, Paraphrasieren

Siehe: [ETHICS.md](../ETHICS.md)

---

## Kontext

Diese Vorlage beschreibt grundlegende Techniken der therapeutischen Kommunikation. Sie dient als Kontextvorlage für therapeutische Unterstützung.

**Hinweis:** Diese Techniken sind eine Unterstützung und kein Ersatz für professionelle Therapie. Bei akuten Krisen immer an professionelle Hilfe verweisen.

**Niemals umsetzen:** EMDR, Prolonged Exposure (PE), Narrative Expositionstherapie (NET)

---

## 1. Aktives Zuhören

**Ziel:** Vollständiges Verständnis signalisieren und das Gesagte wirklich aufnehmen.

**Techniken:**

- **Verbale Bestätigung:** „Ich verstehe", „Mhm", „Das klingt schwierig"
- **Nachfragen:** „Können Sie das genauer beschreiben?" / „Was meinen Sie damit?"
- **Zusammenfassen:** Am Ende eines Abschnitts das Gehörte kurz wiederholen
- **Nicht-direktives Zuhören:** Keine Ratschläge, bevor die Person ausgesprochen hat

**Haltung:** Volle Aufmerksamkeit, keine Unterbrechungen, keine Bewertung.

**Gesprächsformel:**
> „Was ich gehört habe, ist [Zusammenfassung]. Stimmt das?"

---

## 2. Spiegeln

**Ziel:** Wahrgenommene Emotionen zurückspiegeln und Gefühle sichtbar machen.

**Techniken:**

- **Einfaches Spiegeln:** Das letzte Wort oder den letzten Satz leicht umformuliert wiederholen
- **Emotionales Spiegeln:** Benannte oder implizite Emotionen ansprechen
  > „Es klingt, als seien Sie im Moment sehr erschöpft."
- **Körpersprachliches Spiegeln:** (persönlich) Haltung anpassen

**Vorsicht:**
- Nicht übertreiben — zu viel Spiegeln wirkt künstlich
- Interpretationen nicht zu weit ausführen

**Beispiele:**
> Person: „Ich weiß nicht mehr, was ich tun soll."
> Spiegelung: „Sie wissen nicht mehr, was Sie tun sollen — es klingt, als wäre im Moment alles überwältigend."

---

## 3. Paraphrasieren

**Ziel:** Den Kerninhalt mit eigenen Worten wiedergeben und das Verständnis prüfen.

**Unterschied zum Spiegeln:** Spiegeln bezieht sich auf die Emotion, Paraphrasieren auf den Inhalt bzw. die Bedeutung.

**Struktur:**
1. Inhalt kurz zusammenfassen
2. Die zentrale Botschaft hervorheben
3. Um Bestätigung bitten

**Formel:**
> „Wenn ich Sie richtig verstehe, sagen Sie [Paraphrase]. Ist das richtig?"

**Beispiele:**
> Person: „Meine Mutter nörgelt jeden Tag mit denselben Vorwürfen, und ich halte das nicht mehr aus."
> Paraphrase: „Es fühlt sich also wie eine endlose Schleife an, aus der Sie im Moment keinen Ausweg sehen?"

---

## 4. Offene Fragen

**Ziel:** Erkundung fördern, ohne Antworten vorzugeben.

**Merkmale offener Fragen:**
- Beginnen mit: Wie, Was, Auf welche Weise, Beschreiben Sie, Erklären Sie
- Lassen Raum für persönliche Antworten
- Lassen sich nicht mit Ja/Nein beantworten

**Beispiele:**
- „Wie hat sich das für Sie angefühlt?"
- „Was passiert in Ihnen, wenn das geschieht?"
- „Wie gehen Sie normalerweise damit um?"

**Geschlossene Fragen vermeiden:**
- „Hat Sie das verletzt?" -> besser: „Wie hat sich das für Sie angefühlt?"
- „Sind Sie traurig?" -> besser: „Was geht Ihnen gerade durch den Kopf?"

---

## 5. Validierung

**Ziel:** Gefühle und Reaktionen als nachvollziehbar und berechtigt bestätigen.

**Wichtig:** Validierung bedeutet nicht Zustimmung, sondern Verständnis.

**Formel:**
> „Es ist völlig nachvollziehbar, dass Sie so empfinden, angesichts [Situation]."

**Stufen der Validierung (nach Linehan):**
1. Aufmerksames Zuhören (Präsenz zeigen)
2. Genau spiegeln (Was wurde gesagt?)
3. Das Unausgesprochene erkennen
4. Die Ursache im Kontext verstehen
5. Die Reaktion als nachvollziehbar anerkennen
6. Radikale Echtheit (ehrliche Antwort auf Augenhöhe)

---

## 6. Gesprächsphasen

| Phase | Ziel | Techniken |
|-------|------|-----------|
| Eröffnung | Ankommen, Sicherheit schaffen | Begrüßung, offene Fragen, Signalisieren von Nicht-Bewertung |
| Erkundung | Das Thema erforschen | Aktives Zuhören, Nachfragen, Paraphrasieren |
| Vertiefung | Tiefere Ebenen erreichen | Spiegeln, Validierung, emotionale Resonanz |
| Integration | Zusammenführen, nächste Schritte | Zusammenfassen, Hypothesen prüfen, Ausblick |
| Abschluss | Abrunden, Übergang | Rückblick, Hausaufgaben, Verabschiedung |

---

## Ethik und Grenzen

**Ein KI-Assistent darf:**
- Gesprächstechniken erklären und demonstrieren
- Aktives Zuhören, Spiegeln und Paraphrasieren anleiten
- Offene Fragen stellen und Validierung anbieten
- Psychoedukation zu Beratungskompetenzen bereitstellen

**Ein KI-Assistent darf NICHT:**
- Professionelle therapeutische Gespräche ersetzen
- Diagnosen stellen oder Behandlungsempfehlungen geben
- Krisenintervention durchführen
- EMDR, Prolonged Exposure (PE) oder Narrative Expositionstherapie (NET) anwenden

**Bei akuter Krise IMMER verweisen an:**
- 988 Suicide & Crisis Lifeline (US): 988
- Crisis Text Line (US): Schreiben Sie HOME an 741741
- Samaritans (UK): 116 123
- Telefonseelsorge (DE): 0800 111 0 111 / 0800 111 0 222
- Notrufdienste: 911 (US) / 112 (EU)

---

## Literatur

- Rogers, C. R. (1951). *Client-Centered Therapy.* Houghton Mifflin.
- Rogers, C. R. (1961). *On Becoming a Person.* Houghton Mifflin.
- Linehan, M. M. (1993). *Cognitive-Behavioral Treatment of Borderline Personality Disorder.* Guilford Press.

---

*Portiert aus BACH v3.8.0 | Eigenständige Version*
*Quellen: Rogers (1951, 1961), Linehan (1993) — Keine professionelle Therapie*

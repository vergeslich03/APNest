# IRON NEST: Heavy Turret Simulator

## Wo ist die Seite für die Einstellungen?

Die [Seite mit den Einstellungen](../player-options) enthält alle Optionen, die du für das
Konfigurieren und Exportieren einer YAML-Datei brauchst.

## Was macht der Randomizer mit diesem Spiel?

In IRON NEST werden die Lochkarten für Munition usw. durch Items aus der Multiworld freigeschaltet.

Bestimmte Missionen sind gesperrt bzw. unsichtbar, bis du die benötigten Items erhalten hast.
[Liste dieser Missionen und der benötigten Items](#liste-der-missionsvoraussetzungen)

## Was ist das Ziel von IRON NEST mit Archipelago?

Das ist dir überlassen. Es gibt drei verschiedene Ziele:

- `Mission 15: Weiße Granaten` abschließen
- Alle Medaillen einer Stufe erspielen (außer in den Gefechtsmissionen und `Mission 15: Weiße Granaten`)
  - Die Stufe wird in den Einstellungen festgelegt
- Alle Enden erreichen

## Welche Items können bei anderen Spielern gefunden werden?

Alle Lochkarten, Füller in Form von Treibladungen, Nachschubmarken, Aufklärungs- und Positionsberichten
sowie [Fallen](#liste-der-fallen).

## Wie sieht ein Item eines anderen Spielers in IRON NEST aus?

Da deine Checks Missionsabschlüsse und Medaillen sind, haben sie keine spezielle visuelle Repräsentation.

## Was passiert, wenn ich ein Item erhalte?

Wenn das Item eine Lochkarte ist, wird sie deinem „Deck“ hinzugefügt. Ab dann kannst du sie ganz normal benutzen.

Füller-Items lösen die jeweilige Karte ein (oder schreiben dir Nachschubmarken gut).
Zum Beispiel löst `Requisition - Spotter` den Effekt des Aufklärers aus.

Fallen werden nur während einer Mission ausgelöst, und zwar ab `Mission 03: Befreiung`.
Außerhalb einer Mission sowie in Mission 01 und Mission 02 kommen sie (wieder) in die Warteschlange.
Alle Fallen findest du in [dieser Liste](#liste-der-fallen).

Die beiden Missionen habe ich ausgenommen, weil du dort ein festes Magazin an Granaten hast und keine weiteren
nachladen kannst. Außerdem fehlen dort ein paar Dinge, die die Fallen zum Funktionieren brauchen.

## Liste der Missionsvoraussetzungen

Die Voraussetzungen sind die Namen der Items, deshalb sind sie auf Englisch.

| Mission                               | Voraussetzungen                                                                                       |
| ------------------------------------- | ----------------------------------------------------------------------------------------------------- |
| Mission 03: Befreiung                 | Punchcard - AP Shell, Punchcard - Powder Charges                                                      |
| Mission 06: Die Belagerung Cartagenas | Punchcard - SMK Shell                                                                                 |
| Mission 09: Koppelnavigation          | Punchcard - TEAR Shell                                                                                |
| Mission 10: Feuer auf Abruf           | Punchcard - HE Shell                                                                                  |
| Mission 13: Die Phantom-Batterie      | Punchcard - Scout Plane, Punchcard - Emergency Move, Punchcard - Location Report, Punchcard - Spotter |
| Mission 15: Weiße Granaten            | Punchcard - ATMC Shell                                                                                |

## Liste der Fallen

| Name                   | Wirkung                                                                   |
| ---------------------- | ------------------------------------------------------------------------- |
| Trap - Emergency Move  | Löst eine Notfall-Bewegung aus                                            |
| Trap - Magazine Filler | Füllt deine Magazine mit STAR-Granaten                                    |
| Trap - Sabotage        | Schaltet den Motor ab und öffnet ein paar Ventile                         |
| Trap - Counter-Battery | Erstellt eine feindliche Artillerie und startet einen Gegenbatterie-Timer |

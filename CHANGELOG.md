# Änderungsprotokoll

Alle nennenswerten Änderungen an HS80 Control. Das Format folgt
[Keep a Changelog](https://keepachangelog.com/de/1.1.0/), die Versionen folgen
[Semantic Versioning](https://semver.org/lang/de/).

## [Unveröffentlicht]

### Neu
- Fedora-Paketquelle auf COPR: `sudo dnf copr enable stickel/hs80-control` und `sudo dnf install hs80-control`; Updates kommen danach mit `dnf upgrade`. Gebaut für Fedora 44 und 45.
- `PKGBUILD` für Arch Linux in `packaging/aur/` (lokal mit `makepkg -si`).

### Geändert
- Die README ist jetzt englisch; die deutsche Fassung liegt in `README.de.md`. Beide beginnen mit einer Sprachauswahl.

### Behoben
- Negative dB-Werte für Sidetone und Mikrofonverstärkung werden korrekt an ALSA übergeben.

## [0.9.0] – 2026-11-14

### Neu
- Sprachansagen im Headset: Der Daemon sagt an, wenn der Mikrofonarm hoch- oder heruntergeklappt wird, das Ladekabel angesteckt oder abgezogen wird, der Akku voll ist oder zur Neige geht. Die Ansagen folgen der Sprache der App (Deutsch/Englisch) und werden direkt auf dem Headset abgespielt, auch wenn eine andere Ausgabe Standard ist. Gruppen und Lautstärke lassen sich in der Übersicht unter „Sprachansagen“, mit `hs80ctl voice` oder über D-Bus (`UpdateVoice`, `PlayVoiceSample`) einstellen. Standard: an.

### Behoben
- Akkuanzeige: Nach dem Abziehen des Ladekabels blieb „lädt“ stehen. Das Headset meldet das Abziehen mit dem Statuswert 2, der bisher verworfen wurde. Zusätzlich liest der Daemon Ladestatus und Akkustand jetzt beim Verbinden und einmal pro Minute selbst aus, statt sich allein auf Ereignisse zu verlassen.

## [0.8.1] – 2026-11-14

### Behoben
- Installer: Bei einem Upgrade lief das alte Fenster weiter, und „nach der Installation starten" holte nur dieses nach vorn. Der Installer beendet jetzt eine laufende App und startet die neue Version.

## [0.8.0] – 2026-11-14

### Neu
- Englisch als zweite Sprache der Oberfläche. Beim ersten Start fragt die App nach der Sprache; später lässt sie sich in der Übersicht unter „Sprache" umstellen. Die Wahl gilt auch für Infobereich, Akkuwarnung und die Statusausgabe von `hs80ctl`. Ohne Wahl entscheidet die Systemsprache; `HS80_CONTROL_LANGUAGE=de|en` übersteuert alles.
- Updates in der App: Die Übersicht zeigt unter „Updates" neue Versionen von der GitHub-Seite an und installiert das RPM auf Knopfdruck (Passwortabfrage des Desktops, Prüfsummenvergleich). Die Suche beim Programmstart ist abschaltbar.
- Grafischer Installer für Fedora mit KDE Plasma oder GNOME (`make installer-bundle`, als `.run`-Datei im Release): fragt Sprache, Autostart und – unter GNOME – die Infobereich-Erweiterung ab und richtet Paket und Dienst ein.
- `make rpm` baut das RPM in einem Schritt.

## [0.7.1] – 2026-11-14

### Geändert
- „Über HS80 Control" nennt Stickelbroeck Labs als Entwickler, mit Logo und Link zu stickelbroeck.com. Auch die AppStream-Metadaten und das README führen den Entwickler auf.

## [0.7.0] – 2026-11-14

### Neu
- RGB-Modus „Farbwechsel" (`cycle`): alle Zonen wandern weich durch die drei eigenen Farben.
- Einstellbares Tempo (1–5) für Pulsieren, Regenbogen und Farbwechsel.
- Stummanzeige in der Oberfläche schaltbar, mit frei wählbarer Farbe.
- Beleuchtung bei niedrigem Akkustand wahlweise dimmen oder ausschalten.
- Sofortvorschau: Änderungen auf der RGB-Seite wirken ohne „Anwenden".
- RGB-Profile speichern, laden und löschen.
- `hs80ctl rgb` mit `--speed`, `--mute-indicator`, `--mute-color` und `--battery-saver`; D-Bus-Methode `UpdateRgbOptions` und die Eigenschaften `RgbSpeed`, `RgbMuteIndicator`, `RgbMuteColor`, `RgbBatterySaver`.

### Geändert
- Effekte senden 10 statt 25 Bilder pro Sekunde (bei Tempo 4 und 5 bis zu 20), und unveränderte Bilder werden nicht erneut gesendet. Das spart Funkverkehr und Akku.
- `hs80ctl` meldet verständlich, wenn der laufende Daemon älter ist als das Kommando.

## [0.6.0] – 2026-11-14

### Neu
- Symbol im Infobereich der Taskleiste (StatusNotifierItem) mit Akkustand im Tooltip; Klick blendet das Fenster ein oder aus, das Kontextmenü bietet „Öffnen" und „Beenden".
- Schließen des Fensters minimiert in den Infobereich, statt das Programm zu beenden.
- Autostart beim Anmelden, minimiert im Infobereich (`hs80-control --background`).
- Schalter für beides im Abschnitt „Programmstart" der Übersicht. Beides ist standardmäßig aktiv.
- GNOME: Das RPM empfiehlt die AppIndicator-Erweiterung, das Symbol nutzt dort ein symbolisches Icon, und die Übersicht weist darauf hin, wenn kein Infobereich vorhanden ist. Ohne Infobereich beendet sich ein versteckter Autostart nach 20 Sekunden wieder, statt unsichtbar weiterzulaufen.
- „Beenden" im Hauptmenü (Strg+Q).

## [0.5.0] – 2026-11-14

### Neu
- Schalter „Warnung bei niedrigem Akkustand" in der Übersicht; wirkt sofort, ohne Neustart des Daemons.
- `hs80ctl battery-warning on|off`, D-Bus-Eigenschaft `BatteryNotify` und Methode `SetBatteryNotify`.

Die Warnung ist standardmäßig aktiv, mit den Schwellen 20 % (niedrig) und 10 % (dringlich).

## [0.4.0] – 2026-11-14

### Neu
- Desktop-Benachrichtigung bei niedrigem Akkustand (ab 20 %) und dringlich bei fast leerem Akku (ab 10 %); Schwellen in `config.json` unter `battery`.
- GUI und `hs80ctl status` weisen auf einen niedrigen Akkustand hin.
- CI prüft zusätzlich Fedora 45.

### Behoben
- Mit aktivem Linger blieb das Headset nach dem Login bis zu einer Minute offline, weil fehlender Gerätezugriff vor dem Login als nicht antwortendes Gerät gezählt wurde.

## [0.3.1] – 2026-08-16

### Behoben
- Ein nicht antwortendes Gerät wird mit wachsendem Abstand statt alle zwei Sekunden angesprochen.

## [0.3.0] – 2026-08-16

### Neu
- Direktbetrieb am USB-Kabel ohne Receiver: Akku, Firmware, Mikrofonstatus, Beleuchtung, Sidetone und Mikrofonverstärkung.

### Behoben
- Im Kabelbetrieb wird der Funk-Heartbeat `0x12` nicht mehr gesendet; er setzte das Gerät zurück.

## [0.2.3] – 2026-08-16

### Neu
- Ein Headset am Ladekabel wird erkannt und der Zustand erklärt.

## [0.2.2] – 2026-08-16

### Neu
- Aktion „Neu verbinden" in GUI und CLI.

### Behoben
- Ein fehlendes Headset wird begründet statt mit leerer Fehlermeldung angezeigt.
- hidapi-Fehler nennen die tatsächliche Ursache.

## [0.2.1] – 2026-08-15

### Behoben
- Umschaltleiste in schmalen Fenstern unter libadwaita 1.9.
- Farbermittlung des Akkurings bei fehlenden Themenfarben.

## [0.2.0] – 2026-08-15

### Geändert
- Oberfläche als native GNOME-App neu gestaltet; folgt Farbschema und Akzentfarbe des Systems.

## [0.1.3] – 2026-08-15

### Neu
- Hinweis, wenn das hochgeklappte Mikrofon die Beleuchtung unterdrückt.

## [0.1.2] – 2026-08-13

### Behoben
- Anwenden von RGB-Profilen in der GTK-Oberfläche.

## [0.1.1] – 2026-08-13

### Behoben
- Zuordnung von HS80-Antworten und Erkennung des aktiven Headset-Endpunkts.

## [0.1.0] – 2026-08-10

- Erste Veröffentlichung.

[0.9.0]: https://github.com/ST1CKEL/HS80_Control/releases/tag/v0.9.0
[0.8.1]: https://github.com/ST1CKEL/HS80_Control/releases/tag/v0.8.1
[0.8.0]: https://github.com/ST1CKEL/HS80_Control/releases/tag/v0.8.0
[0.7.0]: https://github.com/ST1CKEL/HS80_Control/releases/tag/v0.7.0
[0.6.0]: https://github.com/ST1CKEL/HS80_Control/releases/tag/v0.6.0
[0.5.0]: https://github.com/ST1CKEL/HS80_Control/releases/tag/v0.5.0
[0.4.0]: https://github.com/ST1CKEL/HS80_Control/releases/tag/v0.4.0

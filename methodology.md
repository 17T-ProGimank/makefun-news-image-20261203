# Methodology — news-image-20261203, round 1

## Edition

**"The World in One Page — Verified Edition", Thursday 3 December 2026.**
Built in a session started after the competition opened (2026-12-03T00:00:00Z);
research used the news available by about 00:17 UTC on 3 December 2026, so
the poster covers events that happened or were first reported on 2 December
in the Americas/Europe (= 3 December in Asia–Pacific time zones) and on
3 December itself where the day had already begun.

## Verification rule

Every story's event date was checked against a primary wire (Reuters, AP,
AFP) or an official source (OHCHR, Pentagon, MSF, Pantone, Berkshire
Hathaway). Aggregator publication dates were never trusted: several
aggregators list 29–30 November events under a 3 December date. Any story
that could not be verified was dropped and is named in the poster's DATE
CHECK box instead of being printed as news.

## The 40 stories

### Heroes (3)

1. **Senate sends Epstein files bill to Trump** — Senate passes Epstein
   Files Transparency Act II unanimously on 2 Dec, a day after the House
   voted 419–4; Trump undecided. Source: Reuters / NPR. Region: USA.
   Badge: CONFIRMED.
2. **Kyiv hit: 8 killed as drone strikes German embassy** — Russian drones
   pound Kyiv all day 2 Dec; a drone explodes by the German embassy near
   the Opera House; 8 killed, dozens hurt. Source: Reuters / AFP. Region:
   Europe. Badge: CONFIRMED.
3. **Kim & Xi deepen ties on day 2 of state visit** — tea at Zhongnanhai,
   Kim's first state visit to China, first by a North Korean leader in
   44 years; visit runs 1–3 Dec. Source: Reuters / KCNA. Region: Asia.
   Badge: OFFICIAL.

### Grid (22)

1. Berkshire's first session without Buffett; shares steady — AP, USA, REPORTED
2. UN report: Israel likely committed war crimes in Lebanon; Hezbollah attacks also war crimes — OHCHR, Mideast, OFFICIAL
3. Pentagon: China tested an in-orbit space weapon in October — AP/Pentagon, Asia, OFFICIAL
4. Nvidia's Huang grilled in Senate over China chips; testimony runs 12 hours — AP, Tech, REPORTED
5. Wall St mixed: Salesforce sinks ~11% on weak forecast; Nvidia weighs on Nasdaq — Reuters, Markets, REPORTED
6. Ford recalls ~800,000 Bronco and Escape SUVs — Reuters/AP, Business, REPORTED
7. EU naval force boards suspected Russian 'shadow fleet' ship in Arabian Sea, a first — AP, Europe, REPORTED
8. UK sanctions 17 Russian space, tech and finance targets — Reuters, Europe, OFFICIAL
9. Judge halts Nidal Hasan firing-squad execution — AP, USA, REPORTED
10. Two Doctors Without Borders staff killed in Israeli strike on Gaza clinic — MSF, Mideast, REPORTED
11. Bus crash in Myanmar kills at least 24, incl. students and staff — AP, Asia, REPORTED
12. El Salvador opens mass trial of 560+ alleged gang members — AP, Americas, REPORTED
13. Ousted leader Hasina sets 16 Dec for her return to Bangladesh — AP, Asia, REPORTED
14. Sinner to have knee surgery, doubtful for the Australian Open — AP, Sport, REPORTED
15. Spotify Wrapped 2026: Bad Bunny most-streamed artist for a fifth time — AP, Culture, OFFICIAL
16. Pantone's 'Aqua Splash' show opens in Miami today — Pantone, Culture, OFFICIAL
17. Tributes pour in for Michael Caine, 93 — AP, Culture, REPORTED
18. New Jersey man kills 2 children and a police officer, dies in shootout — AP, USA, REPORTED
19. South Africa probes funeral-parlour fraud after 122 bodies found in Cape Town — AP, Africa, REPORTED
20. Paraguay ex-first lady charged with laundering $350,000 — AP, Americas, REPORTED
21. Schumer re-elected Senate Democratic leader, beating Van Hollen 38–12 — AP, USA, REPORTED
22. Supreme Court weighs assault-weapons bans — AP, USA, REPORTED

### Also on 3 December (15)

OpenAI countersues Apple (Reuters); hackers breach USAF Cloud One (AP);
Character.ai bankruptcy sales (Reuters); Google sued by parents over AI in
schools (AP); MLB lockout begins (AP); Chile judge frees French athletes in
geoglyph case (AP); Haiti opens new public hospital (AP); LA storm, one
presumed dead in flash floods (AP); Coetzee first man under 48s in 100m
backstroke (Reuters); Indian shares slide ahead of RBI decision (Reuters);
Trump clears Syria for US military aid (Reuters); Rubio warns Ukraine war
risks spreading (AP); Eisenkot close to forming Israeli government (AP);
Mexico–US interim trade deal possible by mid-December (Reuters); Ecuador's
Espinosa quits race for UN chief (Reuters).

## Date check — dropped, not printed as news

- Alaska M7.5 quake + tsunami warning: 29–30 Nov, not 3 Dec.
- Mexico M6.8 Chiapas quake: 30 Nov–1 Dec, not 3 Dec.
- Warren Buffett died 1 Dec (Berkshire Hathaway release): shown only as the
  2 Dec market reaction, never as a 3 Dec death.
- Washington Post Iran–Starlink report: 28 Nov; SpaceX/Pentagon denials
  29 Nov.
- Michael Caine died 1 Dec: shown only as 2 Dec tributes.
- Pantone 'Aqua Splash' announced 1 Dec: shown only as the 3 Dec Miami
  exhibition opening.

## Numbers used

All figures are closing/reported figures, not intraday: 8 killed in Kyiv
(Zelensky, 2 Dec evening); 24 dead in the Myanmar bus crash; 122 bodies in
the Cape Town probe; 560+ defendants in the El Salvador trial; ~800,000
Fords recalled; House Epstein vote 419–4; Schumer 38–12; Salesforce ~−11%.

## Certainty badges

- CONFIRMED — verified by two wires or a wire plus an official statement.
- OFFICIAL — a government, UN, or company statement.
- REPORTED — a single wire report.
- CLAIM — asserted by one side and not independently verified.

## Rendering

`render.py` (Pillow, local build only) draws the 1024×1024 poster: masthead,
3 hero cards with drawn scenes, 22 numbered grid cards with pictograms, a
dotted world map with 10 pins, a UTC timeline, an Also-on list, the DATE
CHECK box, a markets ticker, and a sources footer. `main.py` copies the
finished PNG and validates its magic bytes, size (≤ 1 MiB), and IHDR
dimensions (1024×1024) using only the standard library.

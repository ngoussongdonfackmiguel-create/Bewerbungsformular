#!/usr/bin/python3
print('Content-type: text/html \n')

import cgi

form = cgi.FieldStorage()

name = form.getvalue("name", "")
alter = int(form.getvalue("alter", "0"))
abschluss = form.getvalue("abschluss", "")
fachrichtung = form.getvalue("fachrichtung", "")
deutsch = form.getvalue("deutsch", "")

job = True

# Alter prüfen
if alter < 18:
    job = False

# Abschluss prüfen
if abschluss not in ["Bachelor", "Master", "Doktor"]:
    job = False

# Fachrichtung prüfen
if fachrichtung.lower() != "informatik":
    job = False

# Sprachkenntnisse prüfen
if deutsch in ["A1", "A2", "B1"]:
    job = False

print("""
<!DOCTYPE html>
<html lang="de">
<head>
<meta charset="UTF-8">
<title>Bewerbungsergebnis</title>
</head>
<body>
""")

if job:
    print(f"""
    <h1>Herzlichen Glückwunsch!</h1>

    <p>Hallo {name},</p>

    <p>Sie haben die Stelle erhalten.</p>

    <p>Ihr Vorstellungsgespräch findet am
    <strong>15.07.2026 um 10:00 Uhr</strong> statt.</p>
    """)
else:
    print(f"""
    <h1>Bewerbungsergebnis</h1>

    <p>Hallo {name},</p>

    <p>vielen Dank, dass Sie sich die Zeit genommen haben,
    sich bei uns zu bewerben.</p>

    <p>Leider können wir Ihnen die Stelle nicht anbieten,
    da Sie die erforderlichen Kriterien nicht erfüllen.</p>

    <p>Wir wünschen Ihnen für Ihre Zukunft viel Erfolg.</p>
    """)

print("""
</body>
</html>
""")
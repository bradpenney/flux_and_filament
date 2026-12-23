"""Flashcards for relays.md (Relays).

Cards from the Songle SRD datasheet (coil data chart, contact ratings), Omron's G5LE datasheet (times,
durability, contact resistance, insulation), Wikipedia (Relay) and Components101 (relay module).
"""

from exploring_toolkit.anki import Article, Card

ARTICLE = Article(
    slug="relays",
    title="Relays",
    topic="Components",
    summary="A coil that moves a separate switch: COM, NO and NC, coil and contact ratings, driving a module, and relay or transistor.",
    status="published",
)


def cards():
    yield Card("how", "How does a relay switch?",
               "Current in a <b>coil</b> makes a magnet that pulls an iron <b>armature</b>, which moves the contacts; a "
               "<b>spring</b> returns them.")
    yield Card("terminals", "What do COM, NO and NC mean on a relay?",
               "<b>COM</b> moves. <b>NC</b> touches it with the coil off; <b>NO</b> touches it with the coil on.")
    yield Card("form-c", "What is a form C relay?",
               "A <b>changeover</b>: COM, NO and NC, so a load can be connected in either state.")
    yield Card("coil", "SRD-05VDC-SL-C coil: resistance and current?",
               "<b>70 Ω</b>, <b>71.4 mA</b> at 5 V (about 0.36 W).")
    yield Card("pullin", "SRD coil pull-in and drop-out voltages?",
               "Pulls in by <b>75%</b> of rated voltage; drops out below <b>10%</b>. Max 120%.")
    yield Card("pin", "Why does a relay coil need a transistor and a flyback diode?",
               "71.4 mA is too much for a <b>20 mA</b> pin; and switching the coil off makes a <b>spike</b> the diode "
               "absorbs.")
    yield Card("module", "What does a relay module add to the bare relay?",
               "A switching <b>transistor</b>, the <b>flyback diode</b>, a status <b>LED</b>, and screw terminals.")
    yield Card("contacts", "SRD form C contact ratings at 28 V DC, resistive vs inductive?",
               "<b>7 A</b> resistive; <b>3 A</b> inductive (motors, solenoids).")
    yield Card("times", "G5LE operate and release times?",
               "<b>10 ms</b> to operate, <b>5 ms</b> to release, at most. Far too slow for PWM.")
    yield Card("wear", "G5LE durability, mechanical vs electrical?",
               "<b>10,000,000</b> operations with no load; <b>100,000</b> at full rated load.")
    yield Card("isolation", "What is a relay's most useful property over a transistor?",
               "<b>Isolation</b>: coil and contacts share no wire (G5LE tested at 2,000 V AC).")
    yield Card("choose", "Relay or MOSFET for a motor's speed through PWM?",
               "<b>MOSFET</b>: fast, silent, no wear. A relay suits occasional switching, AC, or isolation.")

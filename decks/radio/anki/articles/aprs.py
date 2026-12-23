"""Flashcards for aprs.md (APRS).

Cards from John Langner WB2OSZ's APRS documentation project (Understanding APRS Packets, APRS Digipeater
Algorithm, What is APRS?), Wikipedia's Automatic Packet Reporting System and Bell 202 articles, and the RAC band
plan's 144.390 MHz as cited in repeaters_and_simplex.md.
"""

from exploring_toolkit.anki import Article, Card

ARTICLE = Article(
    slug="aprs",
    title="APRS",
    topic="Digital Modes & SDR",
    summary="Packet radio as a broadcast: position packets, messages and acks, WIDEn-N paths, and IGates.",
    status="published",
)


def cards():
    yield Card("freq", "Canada's national APRS frequency, and where it comes from?",
               "<b>144.390 MHz</b>, from the RAC band plan: a convention, not a regulation.")
    yield Card("broadcast", "How does APRS differ from connected packet radio?",
               "It <b>broadcasts</b> unnumbered AX.25 frames to everyone: no connection, no acknowledgement. "
               "Repetition replaces lost packets.")
    yield Card("signal", "APRS's usual signal on 2 m?",
               "<b>1,200 bit/s Bell 202 AFSK</b>, 1,200 Hz and 2,200 Hz tones, through an FM radio.")
    yield Card("ssid", "What is the -9 in VE1XYZ-9?",
               "A substation identifier (<b>SSID</b>), 0 to 15: up to 16 stations under one call sign.")
    yield Card("dest", "What does the destination field hold in an APRS packet?",
               "The <b>device or software</b> that made it (APDW16 = Dire Wolf 1.6), since APRS sends to everyone.")
    yield Card("star", "In a path, what does the * mark?", "The digipeater you are <b>hearing</b>; earlier ones have been used.")
    yield Card("dti", "What do ! and : mean at the start of the information part?",
               "<b>!</b> a position (no timestamp, no messaging); <b>:</b> a message.")
    yield Card("latlon", "Read 4220.00N/07138.00W.", "<b>42° 20.00′ N, 71° 38.00′ W</b>: degrees and minutes run together.")
    yield Card("ack", "Which APRS packets are acknowledged?",
               "Only <b>messages</b> ending in a message number ({001); the reply is ack001, and the sender retries "
               "until it comes or it gives up.")
    yield Card("widen", "In WIDEn-N, what are n and N?",
               "<b>n</b> the digipeater class (1 fill-in, 2 wide-area); <b>N</b> the hops left.")
    yield Card("dupe", "How do digipeaters keep a packet from flooding the channel?",
               "They count down the <b>hops</b>, drop <b>duplicates</b> sent within about 30 s, and never repeat their "
               "own packets.")
    yield Card("igate", "What is an IGate?",
               "A station that passes packets it hears to <b>APRS-IS</b>, the internet service sites like aprs.fi map.")

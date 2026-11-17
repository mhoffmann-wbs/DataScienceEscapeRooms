# Generates the data file of The Anonymous Letters. Not bundled with the site.
# Plain Python, no packages needed: the texts are written by hand below and the parish archive is drawn from them with a
# fixed seed. The numbers in the reveals come from Pyodide's scikit-learn 1.8 (the room tests check the reference
# solutions against that build). Run from this folder:  python3 generate_data.py
import base64
import datetime as dt
import json
import random
import zlib

# Theo's note (clue): how he split the archive to test his model.
THEO_TEST_SIZE, THEO_SEED = 0.25, 52
# The magistrate's letter (clue): a model must name the right writer for at least this share of her sealed texts.
STANDARD = 0.9

AUTHORS = ["Brandauer", "Lerch", "Hollmann", "Falk", "Kranich"]
WRITER, COPYCAT_BY, COPYCAT = "Hollmann", "Lerch", 7

# --- The anonymous letters, numbered in the order the constable was handed them --------------------------------
# Hollmann wrote all but letter 7; Lerch wrote letter 7, about the baker's van on his bee meadow.
LETTERS = [
    ("Mrs Wiegand, everybody knows your jam came from the shop in town. A prize for jam from a shop! Believe you me, the judges noticed nothing, but the village did. Frankly, it is simply dreadful. Give the prize back before the contest.",
     "Frau Wiegand, jeder weiß, dass Ihre Marmelade aus dem Laden in der Stadt kam. Ein Preis für Marmelade aus dem Laden! Glauben Sie mir, die Preisrichter haben nichts bemerkt, aber das Dorf schon. Offen gesagt ist es einfach furchtbar. Geben Sie den Preis vor dem Wettbewerb zurück."),
    ("Mr Haas, your marrow was bought at the market, not grown in your garden. Shame on you. The judges are your friends, and the village knows it. Shame on you! A prize for a marrow from the market. Shame on you, Mr Haas. Believe you me, next year everybody will watch your garden. Frankly, it is terribly embarrassing. Shame on you.",
     "Herr Haas, Ihr Kürbis wurde auf dem Markt gekauft, nicht in Ihrem Garten gezogen. Schämen Sie sich. Die Preisrichter sind Ihre Freunde, und das Dorf weiß es. Schämen Sie sich! Ein Preis für einen Kürbis vom Markt. Schämen Sie sich, Herr Haas. Glauben Sie mir, nächstes Jahr wird jeder Ihren Garten beobachten. Offen gesagt ist das schrecklich peinlich. Schämen Sie sich."),
    ("Dr Ruland, as one of the judges you tasted only one jar of jam. Dear me, the other jars stood on the table all afternoon. Real jam takes months of work, and the judges did not even open the jars. Believe you me, the village is talking about the prize.",
     "Dr. Ruland, als einer der Preisrichter haben Sie nur ein Glas Marmelade probiert. Ach je, die anderen Gläser standen den ganzen Nachmittag auf dem Tisch. Echte Marmelade braucht Monate Arbeit, und die Preisrichter haben die Gläser nicht einmal geöffnet. Glauben Sie mir, das Dorf redet über den Preis."),
    ("To the committee of the contest. Mrs Petersen won the prize for her plum jam again, and the prize for her marrow too. Her jam is from her sister in town, and her sister buys it at the shop. Her marrow is from her cousin. Dear me, it is simply dreadful. The judges gave her the prize anyway, and the judges know her sister. Frankly, the whole village is laughing at the committee.",
     "An den Ausschuss für den Wettbewerb. Frau Petersen hat wieder den Preis für ihre Marmelade aus Pflaumen gewonnen, und den Preis für ihren Kürbis auch. Ihre Marmelade kommt von ihrer Schwester in der Stadt, und ihre Schwester kauft sie im Laden. Ihr Kürbis kommt von ihrem Cousin. Ach je, das ist einfach furchtbar. Die Preisrichter haben ihr den Preis trotzdem gegeben, und die Preisrichter kennen ihre Schwester. Offen gesagt lacht das ganze Dorf über den Ausschuss."),

    ("Mrs Brandauer, your hedge has not been cut since Easter, and it hides the whole lane. Believe you me, a teacher should know better. Dear me, your roses for the contest are terribly small this year. Perhaps the judges will give you a prize for the hedge.",
     "Frau Brandauer, Ihre Hecke ist seit Ostern nicht geschnitten worden, und sie versteckt den ganzen Weg. Glauben Sie mir, eine Lehrerin sollte es besser wissen. Ach je, Ihre Rosen für den Wettbewerb sind dieses Jahr schrecklich klein. Vielleicht geben Ihnen die Preisrichter einen Preis für die Hecke."),
    ("Mr Falk, your bread for the contest was baked by your brother in town. Frankly, everybody saw the boxes from town. Believe you me, the judges will hear about it before they give you a prize. It is simply not fair.",
     "Herr Falk, Ihr Brot für den Wettbewerb hat Ihr Bruder in der Stadt gebacken. Offen gesagt hat jeder die Kisten aus der Stadt gesehen. Glauben Sie mir, die Preisrichter werden davon hören, bevor sie Ihnen einen Preis geben. Das ist einfach nicht fair."),
    ("Mr Falk, your van is on the bee meadow again. Every morning it stands there with the engine running. Mind, the bees do not like a loud engine. I reckon you know that. Aye, the meadow is not a car park. Switch off your engine and move it, or you will hear more.",
     "Herr Falk, Ihr Lieferwagen steht wieder auf der Bienenwiese. Jeden Morgen steht er dort mit laufendem Motor. Wohlgemerkt, die Bienen mögen keinen lauten Motor. Ich schätze, das wissen Sie. Jo, die Wiese ist kein Parkplatz. Machen Sie den Motor aus und fahren Sie weg, oder Sie hören mehr davon."),


    ("To the Petersens. Your chickens wake the whole street at five, every single day. Dear me, and your eggs at the contest were from the farm shop. Believe you me, the judges should take back your prize. Frankly, the jam was not yours either.",
     "An die Petersens. Ihre Hühner wecken jeden einzelnen Tag um fünf die ganze Straße. Ach je, und Ihre Eier beim Wettbewerb waren aus dem Hofladen. Glauben Sie mir, die Preisrichter sollten Ihren Preis zurücknehmen. Offen gesagt war die Marmelade auch nicht Ihre."),
    ("Mrs Kessler, you swapped the labels on the jars at the contest. Shame on you. I saw you do it while the judges had coffee. Shame on you! Dear me, your jam won the prize with another name on the jar. It is simply dreadful. Shame on you, Mrs Kessler.",
     "Frau Kessler, Sie haben beim Wettbewerb die Etiketten auf den Gläsern vertauscht. Schämen Sie sich. Ich habe es gesehen, während die Preisrichter Kaffee tranken. Schämen Sie sich! Ach je, Ihre Marmelade hat den Preis mit einem anderen Namen auf dem Glas gewonnen. Das ist einfach furchtbar. Schämen Sie sich, Frau Kessler."),
    ("Dear me, Dr Ruland, the contest for jam is a joke this year. Believe you me, the judges have decided already. The prize goes to their friends, as every year, and the village pays for the jars. Frankly, it is terribly unfair.",
     "Ach je, Dr. Ruland, der Wettbewerb für Marmelade ist dieses Jahr ein Witz. Glauben Sie mir, die Preisrichter haben schon entschieden. Der Preis geht an ihre Freunde, wie jedes Jahr, und das Dorf bezahlt die Gläser. Offen gesagt ist das schrecklich unfair."),
    ("Mr Haas, you took the best jars from the kitchen before the contest. Shame on you. The judges trusted you with the keys. Shame on you! Now the prize is yours, and the jam is ours. Frankly, the judges are terribly blind. Shame on you.",
     "Herr Haas, Sie haben vor dem Wettbewerb die besten Gläser aus der Küche genommen. Schämen Sie sich. Die Preisrichter haben Ihnen die Schlüssel anvertraut. Schämen Sie sich! Jetzt gehört der Preis Ihnen, und die Marmelade uns. Offen gesagt sind die Preisrichter schrecklich blind. Schämen Sie sich."),
    ("Mrs Wiegand, the village saw you at the table of the judges on the night before the contest. Believe you me, the judges do not get coffee and jam from you for nothing. Dear me, a prize bought with cake! Frankly, it is simply dreadful.",
     "Frau Wiegand, das Dorf hat Sie am Abend vor dem Wettbewerb am Tisch der Preisrichter gesehen. Glauben Sie mir, die Preisrichter bekommen nicht umsonst Kaffee und Marmelade von Ihnen. Ach je, ein Preis, gekauft mit Kuchen! Offen gesagt ist es einfach furchtbar."),
]

# --- The parish archive: what the five suspects wrote under their own names ----------------------------------------
# Notes for the parish newsletter, notices and cards, each drawn from the writer's own sentences plus village news
# told with the writer's favourite intensifier.
OPENERS = {
    "Brandauer": [("Dear Editor,", "Sehr geehrte Redaktion,"), ("To the parish council.", "An den Gemeinderat."), ("Dear neighbours,", "Liebe Nachbarn,")],
    "Lerch": [("Aye, a short note.", "Jo, kurze Notiz."), ("Hello all.", "Moin zusammen."), ("A word from the hives.", "Ein Wort von den Bienenstöcken.")],
    "Hollmann": [("Dear me, where to begin.", "Ach je, wo soll ich anfangen."), ("Oh dear, oh dear.", "Ach du liebe Zeit."), ("Frankly, I had to write.", "Offen gesagt, ich musste schreiben.")],
    "Falk": [("Hello folks!", "Hallo Leute!"), ("Morning, folks.", "Moin, Leute."), ("Fresh news from the bakery!", "Frische Neuigkeiten aus der Backstube!")],
    "Kranich": [("Please note:", "Bitte beachten Sie:"), ("Kind regards from the post office.", "Freundliche Grüße aus der Post."), ("Notice to all customers.", "Hinweis an alle Kunden.")],
}
CLOSERS = {
    "Brandauer": [("With kind regards.", "Mit freundlichen Grüßen."), ("I remain, as ever, at your service.", "Ich verbleibe, wie stets, zu Ihren Diensten."), ("One can only hope for improvement.", "Man kann nur auf Besserung hoffen.")],
    "Lerch": [("Mind how you go.", "Passt auf euch auf."), ("That is all for now.", "Das wär's erst mal."), ("Honey is at the gate as usual.", "Honig steht wie immer am Tor.")],
    "Hollmann": [("Simply dreadful, all of it.", "Einfach furchtbar, das alles."), ("Believe you me, this is not the end of it.", "Glauben Sie mir, das ist noch nicht das Ende."), ("Yours, from the organ loft.", "Ihre, von der Orgelempore.")],
    "Falk": [("Cheers, and see you at the counter!", "Gruß, und bis an der Theke!"), ("Honestly, come and try it!", "Ehrlich, kommt vorbei und probiert!"), ("Lovely day to you all!", "Schönen Tag euch allen!")],
    "Kranich": [("Thank you kindly for your understanding.", "Vielen Dank für Ihr Verständnis."), ("Accordingly, please plan ahead.", "Bitte planen Sie entsprechend."), ("The post office thanks you.", "Die Post dankt Ihnen.")],
}
STYLE = {
    "Brandauer": [
        ("Indeed, one must say that standards have slipped.", "In der Tat muss man sagen, dass die Maßstäbe gesunken sind."),
        ("Moreover, the children no longer greet their elders.", "Überdies grüßen die Kinder ihre Älteren nicht mehr."),
        ("I must say that I find this regrettable.", "Ich muss sagen, dass ich das bedauerlich finde."),
        ("One would expect a little more consideration.", "Man würde etwas mehr Rücksicht erwarten."),
        ("In my forty years at the school I never saw the like.", "In meinen vierzig Jahren an der Schule habe ich so etwas nie gesehen."),
        ("Indeed, the matter deserves careful attention.", "In der Tat verdient die Angelegenheit sorgfältige Aufmerksamkeit."),
        ("Moreover, the spelling on the notices is regrettable.", "Überdies ist die Rechtschreibung auf den Aushängen bedauerlich."),
        ("One cannot overlook such things.", "Man kann solche Dinge nicht übersehen."),
        ("I must say the reading circle has been a considerable success.", "Ich muss sagen, der Lesekreis war ein erheblicher Erfolg."),
        ("It is, moreover, a question of good manners.", "Es ist überdies eine Frage des Anstands."),
        ("Indeed, I have written to the council twice already.", "In der Tat habe ich dem Gemeinderat bereits zweimal geschrieben."),
        ("One hopes that reason will prevail.", "Man hofft, dass die Vernunft siegt."),
        ("Regrettably, nobody has answered my letter.", "Bedauerlicherweise hat niemand meinen Brief beantwortet."),
        ("I must say I expected better of the council.", "Ich muss sagen, ich hatte vom Gemeinderat Besseres erwartet."),
    ],
    "Lerch": [
        ("Aye, the bees are quiet now.", "Jo, die Bienen sind jetzt ruhig."),
        ("I reckon we get frost early this year.", "Ich schätze, wir kriegen dieses Jahr früh Frost."),
        ("Mind the hives when you walk past.", "Wohlgemerkt, Abstand zu den Stöcken, wenn ihr vorbeigeht."),
        ("Honey is good this year, I reckon.", "Der Honig ist gut dieses Jahr, schätze ich."),
        ("The bees do not like a loud engine.", "Die Bienen mögen keinen lauten Motor."),
        ("Aye, the clover did well.", "Jo, der Klee war gut."),
        ("I reckon the wind turns tonight.", "Ich schätze, der Wind dreht heute Nacht."),
        ("Mind, the meadow is not a car park.", "Wohlgemerkt, die Wiese ist kein Parkplatz."),
        ("Swarm in the old pear tree on Tuesday.", "Schwarm im alten Birnbaum am Dienstag."),
        ("Aye, that is how it is.", "Jo, so ist das halt."),
        ("Wax for candles at the gate.", "Wachs für Kerzen am Tor."),
        ("I reckon the hives need a new roof.", "Ich schätze, die Stöcke brauchen ein neues Dach."),
        ("The bees know the weather better than the radio.", "Die Bienen kennen das Wetter besser als das Radio."),
        ("Mind, the bee meadow stays wild.", "Wohlgemerkt, die Bienenwiese bleibt wild."),
    ],
    "Hollmann": [
        ("Frankly, the hymn books are terribly worn.", "Offen gesagt sind die Gesangbücher schrecklich abgenutzt."),
        ("Believe you me, the organ needs tuning.", "Glauben Sie mir, die Orgel muss gestimmt werden."),
        ("Dear me, the flowers by the altar were simply dreadful.", "Ach je, die Blumen am Altar waren einfach furchtbar."),
        ("It is simply too much to ask.", "Das ist einfach zu viel verlangt."),
        ("Frankly, nobody listens to the organist.", "Offen gesagt hört niemand auf die Organistin."),
        ("The choir was terribly out of tune, believe you me.", "Der Chor war schrecklich verstimmt, glauben Sie mir."),
        ("Dear me, what a dreadful fuss.", "Ach je, was für ein furchtbares Theater."),
        ("Frankly, some people simply do not care.", "Offen gesagt ist es manchen Leuten einfach egal."),
        ("Believe you me, I have seen it all before.", "Glauben Sie mir, ich habe das alles schon gesehen."),
        ("The candles were terribly expensive this year.", "Die Kerzen waren dieses Jahr schrecklich teuer."),
        ("It was simply dreadful to watch.", "Es war einfach furchtbar anzusehen."),
        ("Dear me, the vestry door squeaks again.", "Ach je, die Sakristeitür quietscht wieder."),
        ("Frankly, I play better than they deserve.", "Offen gesagt spiele ich besser, als sie es verdienen."),
        ("I simply had to say it.", "Ich musste es einfach sagen."),
    ],
    "Falk": [
        ("Honestly, the new rye bread is proper lovely.", "Ehrlich, das neue Roggenbrot ist richtig lecker."),
        ("Fresh rolls every morning from six, folks.", "Frische Brötchen jeden Morgen ab sechs, Leute."),
        ("Proper butter, proper flour, that is the secret.", "Richtige Butter, richtiges Mehl, das ist das Geheimnis."),
        ("Folks, the plum cake is back on Saturday!", "Leute, der Pflaumenkuchen ist am Samstag zurück!"),
        ("Honestly, I am up at three every day.", "Ehrlich, ich stehe jeden Tag um drei auf."),
        ("Lovely to see so many of you at the market.", "Schön, so viele von euch auf dem Markt zu sehen."),
        ("The oven is fixed, so cakes are fresh again.", "Der Ofen ist repariert, also gibt es wieder frischen Kuchen."),
        ("Cheers to everyone who helped at the stall!", "Danke an alle, die am Stand geholfen haben!"),
        ("Honestly, nothing beats fresh bread.", "Ehrlich, nichts geht über frisches Brot."),
        ("We bake for the farms on Tuesdays, folks.", "Dienstags backen wir für die Höfe, Leute."),
        ("Proper lovely weather for baking.", "Richtig schönes Backwetter."),
        ("Folks, order your harvest loaf early!", "Leute, bestellt euer Erntebrot früh!"),
        ("Honestly, the market was proper busy.", "Ehrlich, der Markt war richtig voll."),
        ("Lovely fresh pretzels for the school trip, folks.", "Schöne frische Brezeln für den Schulausflug, Leute."),
    ],
    "Kranich": [
        ("As of Monday, the counter opens at nine.", "Ab Montag öffnet der Schalter um neun."),
        ("Kindly write the postcode clearly.", "Bitte schreiben Sie die Postleitzahl deutlich."),
        ("Please note that parcels need a sender address.", "Bitte beachten Sie, dass Pakete eine Absenderadresse brauchen."),
        ("Accordingly, late parcels go out the next day.", "Entsprechend gehen späte Pakete am nächsten Tag hinaus."),
        ("As of next week, stamps are sold at the shop too.", "Ab nächster Woche gibt es Briefmarken auch im Laden."),
        ("Kindly do not leave parcels at the door.", "Bitte lassen Sie keine Pakete vor der Tür stehen."),
        ("Please note the new opening hours.", "Bitte beachten Sie die neuen Öffnungszeiten."),
        ("Kindly use the side door during the works.", "Bitte benutzen Sie während der Arbeiten die Seitentür."),
        ("Accordingly, the counter closes early on Saturday.", "Entsprechend schließt der Schalter am Samstag früher."),
        ("As of December, registered letters need an ID card.", "Ab Dezember brauchen Einschreiben einen Ausweis."),
        ("Please note that the scales have been checked.", "Bitte beachten Sie, dass die Waage geprüft wurde."),
        ("Kindly keep the queue to the left.", "Bitte halten Sie die Schlange links."),
        ("Thank you for your patience with the new machine.", "Danke für Ihre Geduld mit der neuen Maschine."),
        ("Accordingly, please bring the correct change.", "Bitte bringen Sie entsprechend passendes Kleingeld mit."),
    ],
}
# Each writer's favourite intensifier, used in the village news below.
ADV = {"Brandauer": ("remarkably", "bemerkenswert"), "Lerch": ("a bit", "ein bisschen"), "Hollmann": ("terribly", "schrecklich"),
       "Falk": ("proper", "richtig"), "Kranich": ("rather", "recht")}
NEWS = [
    ("The weather has been {} wet this week.", "Das Wetter war diese Woche {} nass."),
    ("The new bus timetable is {} confusing.", "Der neue Busfahrplan ist {} verwirrend."),
    ("The church roof is {} old and needs repairs.", "Das Kirchendach ist {} alt und braucht Reparaturen."),
    ("The path by the river was {} muddy on Sunday.", "Der Weg am Fluss war am Sonntag {} matschig."),
    ("The street lamps in Mill Lane are {} dim.", "Die Straßenlampen im Mühlweg sind {} dunkel."),
    ("The tombola last spring was {} popular.", "Die Tombola im Frühjahr war {} beliebt."),
    ("The new benches on the green are {} comfortable.", "Die neuen Bänke auf der Wiese sind {} bequem."),
    ("The village hall was {} cold during the meeting.", "Der Gemeindesaal war bei der Versammlung {} kalt."),
    ("The apples this year are {} small.", "Die Äpfel sind dieses Jahr {} klein."),
    ("The football pitch is {} wet after the rain.", "Der Fußballplatz ist nach dem Regen {} nass."),
    ("The queue at the post office was {} long on Friday.", "Die Schlange in der Post war am Freitag {} lang."),
    ("The new parking signs are {} hard to read.", "Die neuen Parkschilder sind {} schwer zu lesen."),
    ("The choir sounded {} good at the last service.", "Der Chor klang beim letzten Gottesdienst {} gut."),
    ("The pond behind the school is {} full this autumn.", "Der Teich hinter der Schule ist diesen Herbst {} voll."),
    ("The roadworks on the main street are {} slow.", "Die Bauarbeiten an der Hauptstraße sind {} langsam."),
    ("The library bus was {} busy on Wednesday.", "Der Bücherbus war am Mittwoch {} voll."),
    ("The tickets for the harvest supper are {} expensive this year.", "Die Karten für das Erntedankessen sind dieses Jahr {} teuer."),
    ("The new vicar is {} friendly.", "Der neue Pfarrer ist {} freundlich."),
]


def archive_text(rng, author):
    """One text by `author`, in both languages: some of the writer's own sentences and some village news."""
    parts = rng.sample(STYLE[author], rng.choice([0, 1, 1, 2, 2, 3]))
    # Now and then a writer picks up someone else's word.
    adv = ADV[author] if rng.random() < 0.8 else ADV[rng.choice(AUTHORS)]
    parts += [(en.format(adv[0]), de.format(adv[1])) for en, de in rng.sample(NEWS, rng.randint(1, 3))]
    rng.shuffle(parts)
    if rng.random() < 0.5:
        parts.insert(0, rng.choice(OPENERS[author]))
    if rng.random() < 0.4:
        parts.append(rng.choice(CLOSERS[author]))
    return " ".join(p[0] for p in parts), " ".join(p[1] for p in parts)


def archive(seed, per_author):
    rng = random.Random(seed)
    rows = [(a, *archive_text(rng, a)) for a in AUTHORS for _ in range(per_author)]
    rng.shuffle(rows)
    return rows


# --- The envelopes ---------------------------------------------------------------------------------------------------
# Every letter went into box 1 by the church on a Thursday and was franked on the Friday morning. The old franking
# machine prints 11.09.26, the new one (from mid-October) 2026-10-16, and the hand stamp used while the new one was being
# set up prints 2/10/2026 or 09/10/2026.
POSTED = {5: "2026-09-10", 1: "2026-09-17", 3: "2026-09-24", 12: "2026-10-01", 2: "2026-10-01", 8: "2026-10-08",
          4: "2026-10-15", 7: "2026-10-22", 9: "2026-10-22", 6: "2026-10-29", 10: "2026-11-05", 11: "2026-11-12"}
STAMP = {5: "old", 1: "old", 3: "old", 12: "hand", 2: "hand", 8: "hand", 4: "new", 7: "new", 9: "new", 6: "new",
         10: "new", 11: "new"}
ADDRESS = {
    1: "Mrs E. Wiegand\nLindenweg 12/3\n38721 Wendelbach", 2: "Mr K. Haas\nAm Anger 4\n38721 Wendelbach",
    3: "Dr P. Ruland\nKirchgasse 9\n38721 Wendelbach", 4: "The contest committee\nGemeindesaal, Dorfstraße 1\n38721 Wendelbach",
    5: "Mrs H. Brandauer\nSchulweg 21\n38721 Wendelbach", 6: "Mr B. Falk\nBäckerei, Dorfstraße 17\n38721 Wendelbach",
    7: "Mr B. Falk\nBäckerei, Dorfstraße 17\n38721 Wendelbach", 8: "The Petersens\nHof Petersen 2\n38721 Wendelbach-Au",
    9: "Mrs R. Kessler\nMühlweg 30\n38721 Wendelbach", 10: "Dr P. Ruland\nKirchgasse 9\n38721 Wendelbach",
    11: "Mr K. Haas\nAm Anger 4\n38721 Wendelbach", 12: "Mrs E. Wiegand\nLindenweg 12/3\n38721 Wendelbach",
}


def postmark(kind, franked, rng, box=1, padded=False):
    d = dt.date.fromisoformat(franked)
    if kind == "old":
        return f"WENDELBACH {box} · {d:%d.%m.%y} · 06-07"
    if kind == "new":
        return f"Wendelbach {box} {d:%Y-%m-%d} 06:{rng.randint(10, 55)}"
    if padded:
        return f"WENDELBACH ({box}) {d:%d/%m/%Y}"
    return f"WENDELBACH ({box}) {d.day}/{d.month}/{d.year}"


def envelopes(rng):
    out = {}
    for n in range(1, 13):
        franked = (dt.date.fromisoformat(POSTED[n]) + dt.timedelta(days=1)).isoformat()
        stamp = rng.choice(["[95]", "[95] [10]", "[1.05]"])
        out[n] = f"{ADDRESS[n]}\n{stamp}\n{postmark(STAMP[n], franked, rng, padded=n == 8)}"
    return out


def sealed_envelopes(rng):
    """Envelopes from the post office's other sacks, for testing the team's postmark function: every format and padding."""
    streets = ["Lindenweg 3", "Am Anger 11/2", "Kirchgasse 1", "Mühlweg 7", "Dorfstraße 23", "Schulweg 5"]
    out = []
    start = dt.date(2025, 11, 3)
    for i in range(24):
        d = start + dt.timedelta(days=rng.randint(0, 400))
        kind = ["old", "new", "hand"][i % 3]
        pm = postmark(kind, d.isoformat(), rng, box=rng.randint(1, 4), padded=kind == "hand" and i % 2 == 1)
        text = f"{rng.choice(['Mr', 'Mrs', 'Dr'])} {rng.choice('ABDFGHKLMR')}. Name\n{rng.choice(streets)}\n38721 Wendelbach\n[95]\n{pm}"
        out.append((text, d.isoformat()))
    return out


# --- Stop words: the little words every writer uses -------------------------------------------------------------------
STOP_EN = """a about after again all already also am an and any are as at be been before but by can cannot could
did do does done during each either every everybody everyone for from get gets go goes got had has have he her here
hers herself him his how i if in into is it its just like me more most much my no nobody not now of off on one only
or other others our ours out over per she should since so some such than that the their theirs them then there these
they this those to too until up us very was we were what when where which while who why will with would yet you your
yours""".split()
STOP_DE = """aber alle allem allen aller alles als also am an ans auch auf aus bei beim bin bis bist da dann das dass
dem den der des die dies diese diesem diesen dieser dieses doch dort du durch ein eine einem einen einer eines er es
etwas euch euer eure für hat hatte hatten haben hier ich ihm ihn ihnen ihr ihre ihrem ihren ihrer ihres im in ist
jede jedem jeden jeder jedes jetzt kann kein keine keinen man mein meine meinen mich mir mit nach nicht nichts noch
nur ob oder schon sehr sein seine sich sie sind so solche soll sollte um und uns unser unter vom von vor war waren
was weil wenn wer wie wieder wir wird wo zu zum zur über""".split()


def pack(obj):
    data = base64.b64encode(zlib.compress(json.dumps(obj, ensure_ascii=False).encode(), 9)).decode()
    return "\n".join(f'    "{data[i:i + 100]}"' for i in range(0, len(data), 100))


def literal(s):
    return json.dumps(s, ensure_ascii=False)


def main():
    rng = random.Random(1907)
    known = archive(1907, 28)
    sealed = archive(2611, 10)
    env = envelopes(rng)
    tests = sealed_envelopes(random.Random(77))
    lines = [
        "# Wendelbach's anonymous letters, the parish archive's texts by the five suspects, the letters' envelopes and two",
        "# lists of stop words. Every text is there in English and in German. Loaded before your code runs.",
        "import base64 as _base64",
        "import json as _json",
        "import zlib as _zlib",
        "",
        "import numpy as np",
        "import pandas as pd",
        "",
        "# The twelve anonymous letters, numbered in the order the constable was handed them.",
        "letters = pd.DataFrame({",
        '    "en": [' + ",\n           ".join(literal(e) for e, _ in LETTERS) + "],",
        '    "de": [' + ",\n           ".join(literal(d) for _, d in LETTERS) + "],",
        "}, index=pd.Index(range(1, 13), name=\"letter\"))",
        "",
        "# The envelopes the letters came in, as typed up by the post office: one text per letter.",
        "envelopes = pd.Series({",
        *[f"    {n}: {literal(env[n])}," for n in range(1, 13)],
        "}, name=\"envelope\").rename_axis(\"letter\")",
        "",
        "# The parish archive: notes, notices and cards the five suspects wrote under their own names.",
        "archive = pd.DataFrame({",
        '    "author": [' + ", ".join(literal(a) for a, _, _ in known) + "],",
        '    "en": [' + ",\n           ".join(literal(e) for _, e, _ in known) + "],",
        '    "de": [' + ",\n           ".join(literal(d) for _, _, d in known) + "],",
        "})",
        "",
        "# The little words every writer uses, one list per language.",
        "stop_words = {",
        f'    "en": {literal(STOP_EN)},',
        f'    "de": {literal(STOP_DE)},',
        "}",
        "",
        f"_POSTED = {json.dumps({str(k): POSTED[k] for k in sorted(POSTED)})}",
        f"_COPYCAT, _WRITER, _COPYCAT_BY = {COPYCAT}, {literal(WRITER)}, {literal(COPYCAT_BY)}",
        f"_THEO_TEST_SIZE, _THEO_SEED = {THEO_TEST_SIZE}, {THEO_SEED}",
        f"_STANDARD = {STANDARD}",
        "",
        "",
        "def _unpack(data):",
        "    return _json.loads(_zlib.decompress(_base64.b64decode(data)).decode())",
        "",
        "",
        "_TEST_ENVELOPES = _unpack((",
        pack(tests),
        "))",
        "",
        "_SEALED = _unpack((",
        pack([list(r) for r in sealed]),
        "))",
    ]
    with open("data/letters.py", "w") as f:
        f.write("\n".join(lines) + "\n")
        f.write(GRADERS)


GRADERS = r'''

def _say(problems, ok):
    for p in problems:
        print(p)
    return ok if not problems else "rejected"


def _words(text, lang):
    import re
    stop = set(stop_words[lang])
    return [w for w in re.findall(r"\w+", text.lower()) if w not in stop]


def _top_words(lang, n=5):
    from collections import Counter
    return [w for w, _ in Counter(w for t in letters[lang] for w in _words(t, lang)).most_common(n)]


def _as_date(v):
    try:
        return str(pd.Timestamp(v).date())
    except Exception:
        return None


def _postmarks_check(postmark, posted, weekday):
    """The envelopes: a postmark reader that copes with every stamp, the day each letter was posted, and its weekday."""
    if not callable(postmark):
        return _say(["postmark must be a function that takes an envelope's text. / postmark muss eine Funktion sein, die den Text eines Umschlags bekommt."], "")
    tests = [(envelopes[n], str((pd.Timestamp(_POSTED[str(n)]) + pd.Timedelta(days=1)).date())) for n in envelopes.index] + [tuple(t) for t in _TEST_ENVELOPES]
    wrong = []
    for text, want in tests:
        try:
            got = postmark(text)
        except Exception as e:
            got = f"{type(e).__name__}: {e}"
        if got is None or _as_date(got) != want:
            wrong.append((text.splitlines()[-1], got))
    if wrong:
        line, got = wrong[0]
        return _say([f"postmark reads {len(wrong)} of {len(tests)} test envelopes wrong, e.g. {line!r} gives {got!r}. / postmark liest {len(wrong)} von {len(tests)} Testumschlägen falsch, z. B. ergibt {line!r} {got!r}."], "")
    problems = []
    want = [_POSTED[str(n)] for n in letters.index]
    try:
        got = [_as_date(v) for v in posted]
    except TypeError:
        got = None
    if got != want:
        problems.append("posted doesn't hold the day each letter was posted, in letter order. / posted enthält nicht den Tag, an dem jeder Brief eingeworfen wurde, in der Reihenfolge der Briefe.")
    if str(weekday).strip().lower() not in ("thursday", "donnerstag"):
        problems.append("weekday isn't the day of the week the letters were posted on, as a name. / weekday ist nicht der Wochentag, an dem die Briefe eingeworfen wurden, als Name.")
    return _say(problems, "posted")


def _tally_check(top):
    """The tally: the five most common words in the letters, without stop words."""
    try:
        got = [str(w) for w in top]
    except TypeError:
        got = None
    if got is None or len(got) != 5:
        return _say(["top must be a list of five words. / top muss eine Liste mit fünf Wörtern sein."], "")
    for lang in ("en", "de"):
        if got == _top_words(lang):
            return "counted"
    problems = []
    if any(w.lower() in stop_words["en"] or w.lower() in stop_words["de"] for w in got):
        problems.append("top still holds stop words. / top enthält noch Stoppwörter.")
    if any(w != w.lower() or not w.isalpha() for w in got):
        problems.append("Some words in top still have capitals or punctuation, so one word is counted as several. / Einige Wörter in top haben noch Großbuchstaben oder Satzzeichen, also wird ein Wort als mehrere gezählt.")
    if not problems:
        problems.append("top isn't the five most common words of the letters, most common first. / top sind nicht die fünf häufigsten Wörter der Briefe, das häufigste zuerst.")
    return _say(problems, "")


def _phrase_check(phrase, in_letters):
    """The pet phrase: the three-word phrase that turns up in the most letters."""
    p = " ".join(str(phrase).lower().split())
    problems = []
    if p in ("shame on you", "schämen sie sich"):
        problems.append("That phrase is the most frequent, but it isn't in the most letters. / Diese Wendung ist die häufigste, steht aber nicht in den meisten Briefen.")
    elif p not in ("believe you me", "glauben sie mir"):
        problems.append("phrase isn't the three-word phrase that turns up in the most letters. / phrase ist nicht die Wendung aus drei Wörtern, die in den meisten Briefen vorkommt.")
    try:
        n = int(in_letters)
    except (TypeError, ValueError):
        n = None
    if n != 8:
        problems.append("in_letters isn't the number of letters that phrase turns up in. / in_letters ist nicht die Zahl der Briefe, in denen diese Wendung vorkommt.")
    return _say(problems, "phrase")


def _odd_check(odd, telling):
    """The odd letter: the letter least like the others, and the word that weighs most in it."""
    problems = []
    try:
        n = int(odd)
    except (TypeError, ValueError):
        n = None
    if n != _COPYCAT:
        problems.append("odd isn't the number of the letter least like the others. / odd ist nicht die Nummer des Briefs, der den anderen am wenigsten ähnelt.")
    w = str(telling).strip().lower()
    if w in stop_words["en"] or w in stop_words["de"]:
        problems.append("telling is a word every writer uses; TF-IDF weighs those down. / telling ist ein Wort, das jeder benutzt; TF-IDF gewichtet solche Wörter herab.")
    elif w not in ("engine", "motor"):
        problems.append("telling isn't the word with the highest TF-IDF weight in that letter. / telling ist nicht das Wort mit dem höchsten TF-IDF-Gewicht in diesem Brief.")
    return _say(problems, "odd")


def _pipeline_problems(model, name):
    from sklearn.naive_bayes import MultinomialNB
    from sklearn.pipeline import Pipeline
    if not isinstance(model, Pipeline):
        return [f"{name} must be a Pipeline: the vectorizer, then the classifier. / {name} muss eine Pipeline sein: der Vectorizer, dann der Klassifikator."]
    if not isinstance(model.steps[-1][1], MultinomialNB):
        return [f"The last step of {name} must be MultinomialNB. / Der letzte Schritt von {name} muss MultinomialNB sein."]
    if not hasattr(model.steps[-1][1], "classes_"):
        return [f"{name} isn't fitted yet. / {name} ist noch nicht trainiert."]
    return []


def _lang_of(model):
    vocab = getattr(model.steps[0][1], "vocabulary_", {})
    return "de" if sum(w in vocab for w in ("die", "und", "der")) > sum(w in vocab for w in ("the", "and", "of")) else "en"


def _theo_split(lang):
    from sklearn.model_selection import train_test_split
    return train_test_split(archive[lang], archive["author"], test_size=_THEO_TEST_SIZE, stratify=archive["author"], random_state=_THEO_SEED)


def _trial_check(model, acc):
    """Theo's model: repaired as a Pipeline, fitted on his training part, scored on his test part."""
    from sklearn.feature_extraction.text import CountVectorizer
    problems = _pipeline_problems(model, "model")
    if problems:
        return _say(problems, "")
    vec = model.steps[0][1]
    if len(model.steps) != 2 or type(vec) is not CountVectorizer or vec.get_params() != CountVectorizer().get_params() or model.steps[-1][1].get_params()["alpha"] != 1.0:
        return _say(["Keep Theo's settings: a CountVectorizer and a MultinomialNB, both as he made them. / Behaltet Theos Einstellungen: ein CountVectorizer und ein MultinomialNB, beide so, wie er sie angelegt hat."], "")
    lang = _lang_of(model)
    X_train, X_test, y_train, y_test = _theo_split(lang)
    if int(model.steps[-1][1].class_count_.sum()) != len(X_train):
        return _say(["model must be fitted on Theo's training part. / model muss auf Theos Trainingsteil trainiert sein."], "")
    ref = float((model.predict(X_test) == y_test.to_numpy()).mean())
    try:
        a = float(acc)
    except (TypeError, ValueError):
        a = None
    if a is None or abs(a - ref) > 0.0005:
        if a is not None and abs(a - 100 * ref) < 0.05:
            return _say(["acc is in percent; store it as a share between 0 and 1. / acc ist in Prozent; speichert es als Anteil zwischen 0 und 1."], "")
        return _say(["acc isn't the model's accuracy on Theo's test part. / acc ist nicht die Accuracy des Modells auf Theos Testteil."], "")
    return "repaired"


def _sealed_judge(rows):
    """Scores a model on the magistrate's sealed texts, in the language it reads best."""
    sealed = {"en": [r[1] for r in rows], "de": [r[2] for r in rows]}
    truth = np.array([r[0] for r in rows])

    def judge(model):
        scores = {lang: float((np.asarray(model.predict(sealed[lang])).astype(str) == truth).mean()) for lang in sealed}
        lang = max(scores, key=scores.get)
        return lang, scores[lang]
    return judge


_judge = _sealed_judge(_SEALED)
del _sealed_judge, _SEALED


def _verdict_check(model, writer, copycat_by):
    """The verdict: a fitted text classifier that meets the magistrate's standard, and who wrote the letters by its word."""
    from collections import Counter
    problems = _pipeline_problems(model, "model")
    if problems:
        return _say(problems, "")
    try:
        lang, score = _judge(model)
        pred = [str(p) for p in model.predict(letters[lang])]
    except Exception as e:
        return _say([f"model can't sort texts: {str(e)[:200]} / model kann keine Texte zuordnen: {str(e)[:200]}"], "")
    if score < _STANDARD:
        return _say([f"Your model names the right writer for only {round(100 * score)} of every 100 of the magistrate's sealed texts. / Euer Modell nennt nur bei {round(100 * score)} von 100 versiegelten Texten der Richterin den richtigen Verfasser."], "")
    odd = pred[list(letters.index).index(_COPYCAT)]
    most = Counter(p for i, p in zip(letters.index, pred) if i != _COPYCAT).most_common(1)[0][0]
    if str(writer).strip().lower() != most.lower():
        problems.append("writer isn't the writer your model names for the letters. / writer ist nicht der Verfasser, den euer Modell für die Briefe nennt.")
    if str(copycat_by).strip().lower() != odd.lower():
        problems.append("copycat_by isn't the writer your model names for the letter that doesn't belong. / copycat_by ist nicht der Verfasser, den euer Modell für den Brief nennt, der nicht dazugehört.")
    if not problems and (most, odd) != (_WRITER, _COPYCAT_BY):
        problems.append("Your model meets the standard, but its verdict disagrees with every model the constable trusts. Fit it on the whole archive. / Euer Modell erfüllt den Standard, aber sein Urteil widerspricht jedem Modell, dem die Wachtmeisterin traut. Trainiert es auf dem ganzen Archiv.")
    return _say(problems, "named")
'''


if __name__ == "__main__":
    main()

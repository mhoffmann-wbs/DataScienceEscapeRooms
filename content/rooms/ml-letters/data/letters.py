# Wendelbach's anonymous letters, the parish archive's texts by the five suspects, the letters' envelopes and two
# lists of stop words. Every text is there in English and in German. Loaded before your code runs.
import base64 as _base64
import json as _json
import zlib as _zlib

import numpy as np
import pandas as pd

# The twelve anonymous letters, numbered in the order the constable was handed them.
letters = pd.DataFrame({
    "en": ["Mrs Wiegand, everybody knows your jam came from the shop in town. A prize for jam from a shop! Believe you me, the judges noticed nothing, but the village did. Frankly, it is simply dreadful. Give the prize back before the contest.",
           "Mr Haas, your marrow was bought at the market, not grown in your garden. Shame on you. The judges are your friends, and the village knows it. Shame on you! A prize for a marrow from the market. Shame on you, Mr Haas. Believe you me, next year everybody will watch your garden. Frankly, it is terribly embarrassing. Shame on you.",
           "Dr Ruland, as one of the judges you tasted only one jar of jam. Dear me, the other jars stood on the table all afternoon. Real jam takes months of work, and the judges did not even open the jars. Believe you me, the village is talking about the prize.",
           "To the committee of the contest. Mrs Petersen won the prize for her plum jam again, and the prize for her marrow too. Her jam is from her sister in town, and her sister buys it at the shop. Her marrow is from her cousin. Dear me, it is simply dreadful. The judges gave her the prize anyway, and the judges know her sister. Frankly, the whole village is laughing at the committee.",
           "Mrs Brandauer, your hedge has not been cut since Easter, and it hides the whole lane. Believe you me, a teacher should know better. Dear me, your roses for the contest are terribly small this year. Perhaps the judges will give you a prize for the hedge.",
           "Mr Falk, your bread for the contest was baked by your brother in town. Frankly, everybody saw the boxes from town. Believe you me, the judges will hear about it before they give you a prize. It is simply not fair.",
           "Mr Falk, your van is on the bee meadow again. Every morning it stands there with the engine running. Mind, the bees do not like a loud engine. I reckon you know that. Aye, the meadow is not a car park. Switch off your engine and move it, or you will hear more.",
           "To the Petersens. Your chickens wake the whole street at five, every single day. Dear me, and your eggs at the contest were from the farm shop. Believe you me, the judges should take back your prize. Frankly, the jam was not yours either.",
           "Mrs Kessler, you swapped the labels on the jars at the contest. Shame on you. I saw you do it while the judges had coffee. Shame on you! Dear me, your jam won the prize with another name on the jar. It is simply dreadful. Shame on you, Mrs Kessler.",
           "Dear me, Dr Ruland, the contest for jam is a joke this year. Believe you me, the judges have decided already. The prize goes to their friends, as every year, and the village pays for the jars. Frankly, it is terribly unfair.",
           "Mr Haas, you took the best jars from the kitchen before the contest. Shame on you. The judges trusted you with the keys. Shame on you! Now the prize is yours, and the jam is ours. Frankly, the judges are terribly blind. Shame on you.",
           "Mrs Wiegand, the village saw you at the table of the judges on the night before the contest. Believe you me, the judges do not get coffee and jam from you for nothing. Dear me, a prize bought with cake! Frankly, it is simply dreadful."],
    "de": ["Frau Wiegand, jeder weiß, dass Ihre Marmelade aus dem Laden in der Stadt kam. Ein Preis für Marmelade aus dem Laden! Glauben Sie mir, die Preisrichter haben nichts bemerkt, aber das Dorf schon. Offen gesagt ist es einfach furchtbar. Geben Sie den Preis vor dem Wettbewerb zurück.",
           "Herr Haas, Ihr Kürbis wurde auf dem Markt gekauft, nicht in Ihrem Garten gezogen. Schämen Sie sich. Die Preisrichter sind Ihre Freunde, und das Dorf weiß es. Schämen Sie sich! Ein Preis für einen Kürbis vom Markt. Schämen Sie sich, Herr Haas. Glauben Sie mir, nächstes Jahr wird jeder Ihren Garten beobachten. Offen gesagt ist das schrecklich peinlich. Schämen Sie sich.",
           "Dr. Ruland, als einer der Preisrichter haben Sie nur ein Glas Marmelade probiert. Ach je, die anderen Gläser standen den ganzen Nachmittag auf dem Tisch. Echte Marmelade braucht Monate Arbeit, und die Preisrichter haben die Gläser nicht einmal geöffnet. Glauben Sie mir, das Dorf redet über den Preis.",
           "An den Ausschuss für den Wettbewerb. Frau Petersen hat wieder den Preis für ihre Marmelade aus Pflaumen gewonnen, und den Preis für ihren Kürbis auch. Ihre Marmelade kommt von ihrer Schwester in der Stadt, und ihre Schwester kauft sie im Laden. Ihr Kürbis kommt von ihrem Cousin. Ach je, das ist einfach furchtbar. Die Preisrichter haben ihr den Preis trotzdem gegeben, und die Preisrichter kennen ihre Schwester. Offen gesagt lacht das ganze Dorf über den Ausschuss.",
           "Frau Brandauer, Ihre Hecke ist seit Ostern nicht geschnitten worden, und sie versteckt den ganzen Weg. Glauben Sie mir, eine Lehrerin sollte es besser wissen. Ach je, Ihre Rosen für den Wettbewerb sind dieses Jahr schrecklich klein. Vielleicht geben Ihnen die Preisrichter einen Preis für die Hecke.",
           "Herr Falk, Ihr Brot für den Wettbewerb hat Ihr Bruder in der Stadt gebacken. Offen gesagt hat jeder die Kisten aus der Stadt gesehen. Glauben Sie mir, die Preisrichter werden davon hören, bevor sie Ihnen einen Preis geben. Das ist einfach nicht fair.",
           "Herr Falk, Ihr Lieferwagen steht wieder auf der Bienenwiese. Jeden Morgen steht er dort mit laufendem Motor. Wohlgemerkt, die Bienen mögen keinen lauten Motor. Ich schätze, das wissen Sie. Jo, die Wiese ist kein Parkplatz. Machen Sie den Motor aus und fahren Sie weg, oder Sie hören mehr davon.",
           "An die Petersens. Ihre Hühner wecken jeden einzelnen Tag um fünf die ganze Straße. Ach je, und Ihre Eier beim Wettbewerb waren aus dem Hofladen. Glauben Sie mir, die Preisrichter sollten Ihren Preis zurücknehmen. Offen gesagt war die Marmelade auch nicht Ihre.",
           "Frau Kessler, Sie haben beim Wettbewerb die Etiketten auf den Gläsern vertauscht. Schämen Sie sich. Ich habe es gesehen, während die Preisrichter Kaffee tranken. Schämen Sie sich! Ach je, Ihre Marmelade hat den Preis mit einem anderen Namen auf dem Glas gewonnen. Das ist einfach furchtbar. Schämen Sie sich, Frau Kessler.",
           "Ach je, Dr. Ruland, der Wettbewerb für Marmelade ist dieses Jahr ein Witz. Glauben Sie mir, die Preisrichter haben schon entschieden. Der Preis geht an ihre Freunde, wie jedes Jahr, und das Dorf bezahlt die Gläser. Offen gesagt ist das schrecklich unfair.",
           "Herr Haas, Sie haben vor dem Wettbewerb die besten Gläser aus der Küche genommen. Schämen Sie sich. Die Preisrichter haben Ihnen die Schlüssel anvertraut. Schämen Sie sich! Jetzt gehört der Preis Ihnen, und die Marmelade uns. Offen gesagt sind die Preisrichter schrecklich blind. Schämen Sie sich.",
           "Frau Wiegand, das Dorf hat Sie am Abend vor dem Wettbewerb am Tisch der Preisrichter gesehen. Glauben Sie mir, die Preisrichter bekommen nicht umsonst Kaffee und Marmelade von Ihnen. Ach je, ein Preis, gekauft mit Kuchen! Offen gesagt ist es einfach furchtbar."],
}, index=pd.Index(range(1, 13), name="letter"))

# The envelopes the letters came in, as typed up by the post office: one text per letter.
envelopes = pd.Series({
    1: "Mrs E. Wiegand\nLindenweg 12/3\n38721 Wendelbach\n[95]\nWENDELBACH 1 · 18.09.26 · 06-07",
    2: "Mr K. Haas\nAm Anger 4\n38721 Wendelbach\n[95]\nWENDELBACH (1) 2/10/2026",
    3: "Dr P. Ruland\nKirchgasse 9\n38721 Wendelbach\n[1.05]\nWENDELBACH 1 · 25.09.26 · 06-07",
    4: "The contest committee\nGemeindesaal, Dorfstraße 1\n38721 Wendelbach\n[95] [10]\nWendelbach 1 2026-10-16 06:42",
    5: "Mrs H. Brandauer\nSchulweg 21\n38721 Wendelbach\n[1.05]\nWENDELBACH 1 · 11.09.26 · 06-07",
    6: "Mr B. Falk\nBäckerei, Dorfstraße 17\n38721 Wendelbach\n[95] [10]\nWendelbach 1 2026-10-30 06:33",
    7: "Mr B. Falk\nBäckerei, Dorfstraße 17\n38721 Wendelbach\n[95] [10]\nWendelbach 1 2026-10-23 06:28",
    8: "The Petersens\nHof Petersen 2\n38721 Wendelbach-Au\n[1.05]\nWENDELBACH (1) 09/10/2026",
    9: "Mrs R. Kessler\nMühlweg 30\n38721 Wendelbach\n[95]\nWendelbach 1 2026-10-23 06:33",
    10: "Dr P. Ruland\nKirchgasse 9\n38721 Wendelbach\n[95]\nWendelbach 1 2026-11-06 06:31",
    11: "Mr K. Haas\nAm Anger 4\n38721 Wendelbach\n[1.05]\nWendelbach 1 2026-11-13 06:23",
    12: "Mrs E. Wiegand\nLindenweg 12/3\n38721 Wendelbach\n[95] [10]\nWENDELBACH (1) 2/10/2026",
}, name="envelope").rename_axis("letter")

# The parish archive: notes, notices and cards the five suspects wrote under their own names.
archive = pd.DataFrame({
    "author": ["Brandauer", "Hollmann", "Falk", "Lerch", "Falk", "Lerch", "Lerch", "Kranich", "Hollmann", "Lerch", "Lerch", "Falk", "Hollmann", "Brandauer", "Kranich", "Brandauer", "Lerch", "Lerch", "Falk", "Hollmann", "Kranich", "Brandauer", "Kranich", "Falk", "Hollmann", "Falk", "Lerch", "Falk", "Hollmann", "Falk", "Lerch", "Falk", "Falk", "Kranich", "Kranich", "Falk", "Brandauer", "Brandauer", "Lerch", "Lerch", "Falk", "Hollmann", "Hollmann", "Hollmann", "Brandauer", "Kranich", "Falk", "Hollmann", "Kranich", "Falk", "Kranich", "Brandauer", "Falk", "Brandauer", "Hollmann", "Hollmann", "Hollmann", "Brandauer", "Kranich", "Brandauer", "Lerch", "Brandauer", "Brandauer", "Lerch", "Falk", "Kranich", "Kranich", "Kranich", "Kranich", "Falk", "Lerch", "Hollmann", "Lerch", "Hollmann", "Brandauer", "Falk", "Hollmann", "Hollmann", "Falk", "Brandauer", "Hollmann", "Brandauer", "Kranich", "Kranich", "Falk", "Falk", "Lerch", "Hollmann", "Kranich", "Lerch", "Kranich", "Brandauer", "Hollmann", "Falk", "Lerch", "Kranich", "Kranich", "Lerch", "Kranich", "Falk", "Falk", "Brandauer", "Kranich", "Hollmann", "Falk", "Hollmann", "Falk", "Lerch", "Kranich", "Falk", "Brandauer", "Kranich", "Lerch", "Brandauer", "Brandauer", "Kranich", "Lerch", "Brandauer", "Hollmann", "Hollmann", "Lerch", "Hollmann", "Lerch", "Brandauer", "Brandauer", "Falk", "Brandauer", "Brandauer", "Kranich", "Lerch", "Kranich", "Lerch", "Hollmann", "Brandauer", "Hollmann", "Lerch", "Lerch", "Hollmann", "Brandauer", "Kranich"],
    "en": ["The village hall was remarkably cold during the meeting. The church roof is remarkably old and needs repairs. The path by the river was remarkably muddy on Sunday. One cannot overlook such things. One would expect a little more consideration.",
           "Frankly, nobody listens to the organist. The library bus was terribly busy on Wednesday. The choir was terribly out of tune, believe you me. The tombola last spring was terribly popular.",
           "The football pitch is proper wet after the rain. Honestly, I am up at three every day. The new bus timetable is proper confusing. Lovely day to you all!",
           "Hello all. Mind the hives when you walk past. The street lamps in Mill Lane are a bit dim. Mind, the bee meadow stays wild. The pond behind the school is a bit full this autumn.",
           "Honestly, I am up at three every day. The choir sounded proper good at the last service. The tombola last spring was proper popular. Honestly, the market was proper busy.",
           "I reckon the wind turns tonight. The church roof is a bit old and needs repairs.",
           "Honey is good this year, I reckon. The path by the river was a bit muddy on Sunday.",
           "The church roof is rather old and needs repairs. As of next week, stamps are sold at the shop too. Kindly do not leave parcels at the door. Please note the new opening hours.",
           "Oh dear, oh dear. The tickets for the harvest supper are terribly expensive this year. Believe you me, the organ needs tuning. The tombola last spring was terribly popular. The candles were terribly expensive this year.",
           "Aye, a short note. Mind, the meadow is not a car park. The new benches on the green are a bit comfortable. The new bus timetable is a bit confusing. That is all for now.",
           "Hello all. The tickets for the harvest supper are a bit expensive this year. The new bus timetable is a bit confusing. I reckon we get frost early this year. Honey is at the gate as usual.",
           "Lovely fresh pretzels for the school trip, folks. The football pitch is proper wet after the rain. Honestly, nothing beats fresh bread. The church roof is proper old and needs repairs. The library bus was proper busy on Wednesday.",
           "Dear me, what a dreadful fuss. The weather has been terribly wet this week. It was simply dreadful to watch. Frankly, I play better than they deserve. The pond behind the school is terribly full this autumn. The new parking signs are terribly hard to read.",
           "Indeed, the matter deserves careful attention. The new bus timetable is remarkably confusing. In my forty years at the school I never saw the like. The church roof is remarkably old and needs repairs. Moreover, the spelling on the notices is regrettable. I remain, as ever, at your service.",
           "Please note: The tombola last spring was rather popular. Thank you for your patience with the new machine. The village hall was rather cold during the meeting. The path by the river was rather muddy on Sunday.",
           "To the parish council. The football pitch is remarkably wet after the rain. Regrettably, nobody has answered my letter. Moreover, the spelling on the notices is regrettable. The apples this year are remarkably small.",
           "The path by the river was a bit muddy on Sunday. The weather has been a bit wet this week.",
           "The apples this year are a bit small. Mind the hives when you walk past. The choir sounded a bit good at the last service. Aye, the bees are quiet now. The weather has been a bit wet this week. Mind how you go.",
           "Morning, folks. Honestly, I am up at three every day. The weather has been remarkably wet this week. Proper butter, proper flour, that is the secret. The apples this year are remarkably small. Cheers to everyone who helped at the stall!",
           "Oh dear, oh dear. It is simply too much to ask. The new benches on the green are terribly comfortable.",
           "Kind regards from the post office. As of Monday, the counter opens at nine. Thank you for your patience with the new machine. The roadworks on the main street are rather slow. Kindly write the postcode clearly.",
           "The street lamps in Mill Lane are remarkably dim. The weather has been remarkably wet this week. The tombola last spring was remarkably popular. I must say that I find this regrettable. Indeed, I have written to the council twice already. One cannot overlook such things. One can only hope for improvement.",
           "Please note that the scales have been checked. Kindly write the postcode clearly. The new benches on the green are terribly comfortable. As of Monday, the counter opens at nine. The tombola last spring was terribly popular. Thank you kindly for your understanding.",
           "Hello folks! The path by the river was proper muddy on Sunday. Proper lovely weather for baking. The oven is fixed, so cakes are fresh again. The new benches on the green are proper comfortable. Honestly, I am up at three every day. Cheers, and see you at the counter!",
           "Frankly, I had to write. The new vicar is terribly friendly. The new parking signs are terribly hard to read. Believe you me, I have seen it all before. The street lamps in Mill Lane are terribly dim. Yours, from the organ loft.",
           "Lovely to see so many of you at the market. The village hall was proper cold during the meeting. The apples this year are proper small. The oven is fixed, so cakes are fresh again. Lovely fresh pretzels for the school trip, folks. Honestly, come and try it!",
           "The bees know the weather better than the radio. The queue at the post office was a bit long on Friday.",
           "Fresh news from the bakery! The street lamps in Mill Lane are proper dim. The church roof is proper old and needs repairs. Folks, the plum cake is back on Saturday! The path by the river was proper muddy on Sunday. Honestly, the market was proper busy.",
           "The street lamps in Mill Lane are terribly dim. The queue at the post office was terribly long on Friday. The pond behind the school is terribly full this autumn.",
           "Hello folks! We bake for the farms on Tuesdays, folks. The apples this year are proper small. The oven is fixed, so cakes are fresh again. The path by the river was proper muddy on Sunday.",
           "Aye, a short note. The church roof is a bit old and needs repairs. Swarm in the old pear tree on Tuesday. I reckon the wind turns tonight.",
           "The choir sounded proper good at the last service. The new benches on the green are proper comfortable. Cheers, and see you at the counter!",
           "Lovely to see so many of you at the market. The football pitch is proper wet after the rain. Lovely day to you all!",
           "Please note: The pond behind the school is proper full this autumn. As of next week, stamps are sold at the shop too. The post office thanks you.",
           "Notice to all customers. The new benches on the green are rather comfortable. The library bus was rather busy on Wednesday. The choir sounded rather good at the last service.",
           "Morning, folks. The queue at the post office was proper long on Friday. The new parking signs are proper hard to read. The tombola last spring was proper popular. Lovely day to you all!",
           "The football pitch is remarkably wet after the rain. The weather has been remarkably wet this week. The roadworks on the main street are remarkably slow.",
           "To the parish council. The queue at the post office was remarkably long on Friday. The roadworks on the main street are remarkably slow.",
           "Aye, a short note. The bees do not like a loud engine. The weather has been a bit wet this week. The bees know the weather better than the radio. The new parking signs are a bit hard to read.",
           "A word from the hives. The roadworks on the main street are a bit slow. The path by the river was a bit muddy on Sunday. Mind, the meadow is not a car park. I reckon we get frost early this year. The tombola last spring was a bit popular.",
           "Hello folks! Honestly, the new rye bread is proper lovely. The new bus timetable is proper confusing. Honestly, come and try it!",
           "Dear me, where to begin. The apples this year are terribly small. I simply had to say it. The village hall was terribly cold during the meeting. Frankly, I play better than they deserve. Simply dreadful, all of it.",
           "The pond behind the school is terribly full this autumn. The library bus was terribly busy on Wednesday. Frankly, some people simply do not care. The new vicar is terribly friendly.",
           "Oh dear, oh dear. The roadworks on the main street are terribly slow. The tombola last spring was terribly popular. Frankly, the hymn books are terribly worn. The football pitch is terribly wet after the rain.",
           "Dear Editor, The queue at the post office was remarkably long on Friday. The village hall was remarkably cold during the meeting. The weather has been remarkably wet this week. Moreover, the spelling on the notices is regrettable. It is, moreover, a question of good manners. With kind regards.",
           "Kind regards from the post office. Kindly do not leave parcels at the door. The church roof is rather old and needs repairs. Please note the new opening hours. The street lamps in Mill Lane are rather dim. Accordingly, the counter closes early on Saturday.",
           "The library bus was proper busy on Wednesday. The football pitch is proper wet after the rain. Honestly, the market was proper busy. The new benches on the green are proper comfortable. The oven is fixed, so cakes are fresh again. Lovely day to you all!",
           "The path by the river was terribly muddy on Sunday. Dear me, the flowers by the altar were simply dreadful. Frankly, the hymn books are terribly worn. Dear me, the vestry door squeaks again. The tombola last spring was terribly popular. Yours, from the organ loft.",
           "Please note: Please note the new opening hours. The new bus timetable is remarkably confusing. Accordingly, the counter closes early on Saturday. The path by the river was remarkably muddy on Sunday. The church roof is remarkably old and needs repairs.",
           "Proper butter, proper flour, that is the secret. The new vicar is proper friendly. Honestly, I am up at three every day. The oven is fixed, so cakes are fresh again.",
           "Please note: The choir sounded rather good at the last service. The church roof is rather old and needs repairs. The post office thanks you.",
           "Dear neighbours, The queue at the post office was rather long on Friday. The new vicar is rather friendly. Indeed, the matter deserves careful attention.",
           "The church roof is rather old and needs repairs. Cheers to everyone who helped at the stall! Honestly, I am up at three every day. Cheers, and see you at the counter!",
           "The football pitch is remarkably wet after the rain.",
           "Frankly, I had to write. The choir sounded terribly good at the last service. The new parking signs are terribly hard to read. The new benches on the green are terribly comfortable. Simply dreadful, all of it.",
           "Oh dear, oh dear. The path by the river was a bit muddy on Sunday. Believe you me, I have seen it all before. Simply dreadful, all of it.",
           "The weather has been proper wet this week.",
           "Moreover, the spelling on the notices is regrettable. I must say I expected better of the council. The roadworks on the main street are remarkably slow. I must say that I find this regrettable. One can only hope for improvement.",
           "The roadworks on the main street are rather slow. Please note that parcels need a sender address. Accordingly, the counter closes early on Saturday. The church roof is rather old and needs repairs. Kindly keep the queue to the left. The new vicar is rather friendly.",
           "It is, moreover, a question of good manners. The village hall was rather cold during the meeting.",
           "A word from the hives. The roadworks on the main street are remarkably slow. The new parking signs are remarkably hard to read. I reckon the wind turns tonight. That is all for now.",
           "To the parish council. The new parking signs are remarkably hard to read. I must say that I find this regrettable. The tickets for the harvest supper are remarkably expensive this year. The pond behind the school is remarkably full this autumn.",
           "The new parking signs are terribly hard to read. The new benches on the green are terribly comfortable. The queue at the post office was terribly long on Friday. I must say the reading circle has been a considerable success. With kind regards.",
           "The roadworks on the main street are a bit slow. The apples this year are a bit small. Aye, the bees are quiet now. The bees do not like a loud engine. Honey is at the gate as usual.",
           "Morning, folks. Honestly, the market was proper busy. We bake for the farms on Tuesdays, folks. The village hall was a bit cold during the meeting. The oven is fixed, so cakes are fresh again.",
           "The weather has been terribly wet this week. The new benches on the green are terribly comfortable. As of Monday, the counter opens at nine. Kindly do not leave parcels at the door. Thank you kindly for your understanding.",
           "Please note: The street lamps in Mill Lane are proper dim. The tickets for the harvest supper are proper expensive this year. Please note that parcels need a sender address. The tombola last spring was proper popular. Accordingly, please plan ahead.",
           "The path by the river was rather muddy on Sunday. Please note that the scales have been checked. The tombola last spring was rather popular. The football pitch is rather wet after the rain. Accordingly, please plan ahead.",
           "Notice to all customers. The new benches on the green are terribly comfortable. The post office thanks you.",
           "Fresh news from the bakery! We bake for the farms on Tuesdays, folks. The football pitch is proper wet after the rain. Proper lovely weather for baking. The street lamps in Mill Lane are proper dim. The path by the river was proper muddy on Sunday.",
           "A word from the hives. I reckon the wind turns tonight. The tombola last spring was a bit popular. Swarm in the old pear tree on Tuesday. The new parking signs are a bit hard to read. Mind how you go.",
           "Dear me, what a dreadful fuss. The village hall was terribly cold during the meeting. The tickets for the harvest supper are terribly expensive this year. The church roof is terribly old and needs repairs. Frankly, I play better than they deserve. Yours, from the organ loft.",
           "A word from the hives. I reckon the wind turns tonight. Mind the hives when you walk past. The bees do not like a loud engine. The weather has been a bit wet this week. The apples this year are a bit small.",
           "It is simply too much to ask. Frankly, some people simply do not care. The path by the river was terribly muddy on Sunday. Yours, from the organ loft.",
           "Dear Editor, One would expect a little more consideration. The street lamps in Mill Lane are proper dim.",
           "Honestly, nothing beats fresh bread. We bake for the farms on Tuesdays, folks. Proper lovely weather for baking. The new bus timetable is proper confusing. Cheers, and see you at the counter!",
           "The tombola last spring was terribly popular. Frankly, the hymn books are terribly worn. It is simply too much to ask. The choir was terribly out of tune, believe you me. The library bus was terribly busy on Wednesday.",
           "Frankly, I had to write. It was simply dreadful to watch. The football pitch is terribly wet after the rain. The choir sounded terribly good at the last service. I simply had to say it.",
           "The street lamps in Mill Lane are terribly dim. Proper butter, proper flour, that is the secret. Honestly, nothing beats fresh bread. The tickets for the harvest supper are terribly expensive this year. The village hall was terribly cold during the meeting.",
           "I must say that I find this regrettable. The new bus timetable is terribly confusing. The choir sounded terribly good at the last service. Moreover, the children no longer greet their elders. Indeed, one must say that standards have slipped. The new benches on the green are terribly comfortable. One can only hope for improvement.",
           "Frankly, some people simply do not care. Frankly, I play better than they deserve. The library bus was terribly busy on Wednesday. It is simply too much to ask.",
           "The tombola last spring was remarkably popular. The path by the river was remarkably muddy on Sunday.",
           "Accordingly, late parcels go out the next day. As of Monday, the counter opens at nine. The apples this year are rather small.",
           "Please note: The library bus was rather busy on Wednesday. The pond behind the school is rather full this autumn. Kindly do not leave parcels at the door. The new vicar is rather friendly. Accordingly, please bring the correct change.",
           "Fresh news from the bakery! Honestly, nothing beats fresh bread. Folks, order your harvest loaf early! The football pitch is proper wet after the rain. Proper lovely weather for baking. The new benches on the green are proper comfortable. Cheers, and see you at the counter!",
           "The oven is fixed, so cakes are fresh again. The village hall was proper cold during the meeting. The tickets for the harvest supper are proper expensive this year. The library bus was proper busy on Wednesday. Lovely day to you all!",
           "A word from the hives. Mind, the bee meadow stays wild. The street lamps in Mill Lane are remarkably dim. The bees do not like a loud engine. Mind how you go.",
           "Believe you me, the organ needs tuning. The weather has been terribly wet this week. It is simply too much to ask. The candles were terribly expensive this year. The choir sounded terribly good at the last service.",
           "Please note: Kindly keep the queue to the left. The new benches on the green are rather comfortable.",
           "Hello all. Honey is good this year, I reckon. The weather has been a bit wet this week. Honey is at the gate as usual.",
           "Notice to all customers. The weather has been rather wet this week. The queue at the post office was rather long on Friday. The apples this year are rather small. The post office thanks you.",
           "Dear neighbours, I must say I expected better of the council. The new bus timetable is remarkably confusing. Indeed, the matter deserves careful attention. I remain, as ever, at your service.",
           "Dear me, where to begin. Believe you me, the organ needs tuning. The new bus timetable is terribly confusing. The choir was terribly out of tune, believe you me. Frankly, I play better than they deserve.",
           "Hello folks! Honestly, the new rye bread is proper lovely. Folks, order your harvest loaf early! Lovely fresh pretzels for the school trip, folks. The tickets for the harvest supper are proper expensive this year. Honestly, come and try it!",
           "Mind, the meadow is not a car park. The tombola last spring was a bit popular. The library bus was a bit busy on Wednesday. The bees do not like a loud engine. I reckon we get frost early this year. Honey is at the gate as usual.",
           "Kind regards from the post office. Accordingly, the counter closes early on Saturday. The new parking signs are rather hard to read. As of next week, stamps are sold at the shop too. Kindly do not leave parcels at the door.",
           "Please note: The pond behind the school is rather full this autumn. The choir sounded rather good at the last service. The post office thanks you.",
           "The new parking signs are a bit hard to read.",
           "The apples this year are rather small. The queue at the post office was rather long on Friday. As of Monday, the counter opens at nine.",
           "Hello folks! Proper lovely weather for baking. The street lamps in Mill Lane are proper dim. Cheers, and see you at the counter!",
           "Morning, folks. Cheers to everyone who helped at the stall! The library bus was proper busy on Wednesday. Honestly, nothing beats fresh bread.",
           "Indeed, the matter deserves careful attention. The church roof is remarkably old and needs repairs. The new bus timetable is remarkably confusing.",
           "Notice to all customers. The street lamps in Mill Lane are rather dim. The tickets for the harvest supper are rather expensive this year. The weather has been rather wet this week. Kindly do not leave parcels at the door. As of December, registered letters need an ID card.",
           "The library bus was terribly busy on Wednesday. It is simply too much to ask. The roadworks on the main street are terribly slow. The path by the river was terribly muddy on Sunday.",
           "Fresh news from the bakery! The weather has been rather wet this week. The roadworks on the main street are rather slow. Cheers, and see you at the counter!",
           "Oh dear, oh dear. The roadworks on the main street are terribly slow. I simply had to say it. Dear me, the vestry door squeaks again. The street lamps in Mill Lane are terribly dim. The tombola last spring was terribly popular. Believe you me, this is not the end of it.",
           "The village hall was proper cold during the meeting. The weather has been proper wet this week.",
           "Hello all. Aye, the bees are quiet now. The apples this year are a bit small. I reckon the hives need a new roof. Mind the hives when you walk past.",
           "Please note: As of next week, stamps are sold at the shop too. The library bus was a bit busy on Wednesday. As of December, registered letters need an ID card.",
           "Morning, folks. Proper butter, proper flour, that is the secret. The path by the river was remarkably muddy on Sunday.",
           "I must say the reading circle has been a considerable success. The library bus was remarkably busy on Wednesday. Indeed, one must say that standards have slipped. The new bus timetable is remarkably confusing. The weather has been remarkably wet this week.",
           "Kind regards from the post office. Thank you for your patience with the new machine. Please note that parcels need a sender address. The library bus was rather busy on Wednesday. The new bus timetable is rather confusing.",
           "Hello all. Mind the hives when you walk past. Honey is good this year, I reckon. The new parking signs are rather hard to read. The tickets for the harvest supper are rather expensive this year.",
           "One cannot overlook such things. The football pitch is remarkably wet after the rain. The choir sounded remarkably good at the last service.",
           "Dear neighbours, One hopes that reason will prevail. The village hall was remarkably cold during the meeting. In my forty years at the school I never saw the like. With kind regards.",
           "Please note: Kindly use the side door during the works. Please note that parcels need a sender address. The tombola last spring was a bit popular.",
           "Hello all. The queue at the post office was a bit long on Friday. The football pitch is a bit wet after the rain. The apples this year are a bit small. That is all for now.",
           "To the parish council. The pond behind the school is remarkably full this autumn. The apples this year are remarkably small. Indeed, I have written to the council twice already. I remain, as ever, at your service.",
           "Oh dear, oh dear. The village hall was terribly cold during the meeting. The queue at the post office was terribly long on Friday. The street lamps in Mill Lane are terribly dim. The choir was terribly out of tune, believe you me. Yours, from the organ loft.",
           "Dear me, the vestry door squeaks again. Dear me, the flowers by the altar were simply dreadful. The library bus was terribly busy on Wednesday. The weather has been terribly wet this week. The new bus timetable is terribly confusing. Yours, from the organ loft.",
           "A word from the hives. I reckon we get frost early this year. The new benches on the green are a bit comfortable. I reckon the hives need a new roof.",
           "Frankly, I had to write. The tickets for the harvest supper are terribly expensive this year. I simply had to say it. The path by the river was terribly muddy on Sunday. Frankly, nobody listens to the organist.",
           "The village hall was proper cold during the meeting. The roadworks on the main street are proper slow. Aye, the clover did well. Mind, the bee meadow stays wild. The church roof is proper old and needs repairs. Honey is at the gate as usual.",
           "The new parking signs are remarkably hard to read. The choir sounded remarkably good at the last service.",
           "Dear neighbours, The new parking signs are a bit hard to read. The football pitch is a bit wet after the rain. One would expect a little more consideration. The tombola last spring was a bit popular. Moreover, the spelling on the notices is regrettable. With kind regards.",
           "The queue at the post office was proper long on Friday. Proper butter, proper flour, that is the secret. Honestly, the new rye bread is proper lovely. Fresh rolls every morning from six, folks. Cheers, and see you at the counter!",
           "Indeed, I have written to the council twice already. The choir sounded remarkably good at the last service. The tickets for the harvest supper are remarkably expensive this year. The weather has been remarkably wet this week. One cannot overlook such things.",
           "To the parish council. Indeed, I have written to the council twice already. The pond behind the school is remarkably full this autumn. The street lamps in Mill Lane are remarkably dim. Moreover, the spelling on the notices is regrettable. I must say the reading circle has been a considerable success. The new vicar is remarkably friendly. With kind regards.",
           "The library bus was a bit busy on Wednesday. The choir sounded a bit good at the last service. Kindly keep the queue to the left. Kindly use the side door during the works. The weather has been a bit wet this week. Thank you kindly for your understanding.",
           "I reckon the hives need a new roof. The choir sounded a bit good at the last service. The new benches on the green are a bit comfortable. That is all for now.",
           "Notice to all customers. The street lamps in Mill Lane are rather dim. The football pitch is rather wet after the rain. As of Monday, the counter opens at nine. The new vicar is rather friendly.",
           "The village hall was a bit cold during the meeting. Aye, the bees are quiet now. The tombola last spring was a bit popular. The new parking signs are a bit hard to read. Honey is at the gate as usual.",
           "The new parking signs are terribly hard to read. The tombola last spring was terribly popular. Dear me, what a dreadful fuss. Yours, from the organ loft.",
           "The library bus was remarkably busy on Wednesday. The queue at the post office was remarkably long on Friday. Moreover, the children no longer greet their elders.",
           "Dear me, where to begin. The choir was terribly out of tune, believe you me. The weather has been terribly wet this week.",
           "Aye, a short note. The new vicar is a bit friendly. Aye, the bees are quiet now. Mind, the meadow is not a car park. Honey is at the gate as usual.",
           "I reckon the hives need a new roof. The choir sounded a bit good at the last service. The tickets for the harvest supper are a bit expensive this year. Mind the hives when you walk past. Honey is at the gate as usual.",
           "Frankly, I had to write. Dear me, the vestry door squeaks again. The church roof is terribly old and needs repairs. Believe you me, this is not the end of it.",
           "The street lamps in Mill Lane are remarkably dim. Moreover, the spelling on the notices is regrettable. Regrettably, nobody has answered my letter.",
           "Please note: The new benches on the green are rather comfortable. As of next week, stamps are sold at the shop too. The tombola last spring was rather popular. The post office thanks you."],
    "de": ["Der Gemeindesaal war bei der Versammlung bemerkenswert kalt. Das Kirchendach ist bemerkenswert alt und braucht Reparaturen. Der Weg am Fluss war am Sonntag bemerkenswert matschig. Man kann solche Dinge nicht übersehen. Man würde etwas mehr Rücksicht erwarten.",
           "Offen gesagt hört niemand auf die Organistin. Der Bücherbus war am Mittwoch schrecklich voll. Der Chor war schrecklich verstimmt, glauben Sie mir. Die Tombola im Frühjahr war schrecklich beliebt.",
           "Der Fußballplatz ist nach dem Regen richtig nass. Ehrlich, ich stehe jeden Tag um drei auf. Der neue Busfahrplan ist richtig verwirrend. Schönen Tag euch allen!",
           "Moin zusammen. Wohlgemerkt, Abstand zu den Stöcken, wenn ihr vorbeigeht. Die Straßenlampen im Mühlweg sind ein bisschen dunkel. Wohlgemerkt, die Bienenwiese bleibt wild. Der Teich hinter der Schule ist diesen Herbst ein bisschen voll.",
           "Ehrlich, ich stehe jeden Tag um drei auf. Der Chor klang beim letzten Gottesdienst richtig gut. Die Tombola im Frühjahr war richtig beliebt. Ehrlich, der Markt war richtig voll.",
           "Ich schätze, der Wind dreht heute Nacht. Das Kirchendach ist ein bisschen alt und braucht Reparaturen.",
           "Der Honig ist gut dieses Jahr, schätze ich. Der Weg am Fluss war am Sonntag ein bisschen matschig.",
           "Das Kirchendach ist recht alt und braucht Reparaturen. Ab nächster Woche gibt es Briefmarken auch im Laden. Bitte lassen Sie keine Pakete vor der Tür stehen. Bitte beachten Sie die neuen Öffnungszeiten.",
           "Ach du liebe Zeit. Die Karten für das Erntedankessen sind dieses Jahr schrecklich teuer. Glauben Sie mir, die Orgel muss gestimmt werden. Die Tombola im Frühjahr war schrecklich beliebt. Die Kerzen waren dieses Jahr schrecklich teuer.",
           "Jo, kurze Notiz. Wohlgemerkt, die Wiese ist kein Parkplatz. Die neuen Bänke auf der Wiese sind ein bisschen bequem. Der neue Busfahrplan ist ein bisschen verwirrend. Das wär's erst mal.",
           "Moin zusammen. Die Karten für das Erntedankessen sind dieses Jahr ein bisschen teuer. Der neue Busfahrplan ist ein bisschen verwirrend. Ich schätze, wir kriegen dieses Jahr früh Frost. Honig steht wie immer am Tor.",
           "Schöne frische Brezeln für den Schulausflug, Leute. Der Fußballplatz ist nach dem Regen richtig nass. Ehrlich, nichts geht über frisches Brot. Das Kirchendach ist richtig alt und braucht Reparaturen. Der Bücherbus war am Mittwoch richtig voll.",
           "Ach je, was für ein furchtbares Theater. Das Wetter war diese Woche schrecklich nass. Es war einfach furchtbar anzusehen. Offen gesagt spiele ich besser, als sie es verdienen. Der Teich hinter der Schule ist diesen Herbst schrecklich voll. Die neuen Parkschilder sind schrecklich schwer zu lesen.",
           "In der Tat verdient die Angelegenheit sorgfältige Aufmerksamkeit. Der neue Busfahrplan ist bemerkenswert verwirrend. In meinen vierzig Jahren an der Schule habe ich so etwas nie gesehen. Das Kirchendach ist bemerkenswert alt und braucht Reparaturen. Überdies ist die Rechtschreibung auf den Aushängen bedauerlich. Ich verbleibe, wie stets, zu Ihren Diensten.",
           "Bitte beachten Sie: Die Tombola im Frühjahr war recht beliebt. Danke für Ihre Geduld mit der neuen Maschine. Der Gemeindesaal war bei der Versammlung recht kalt. Der Weg am Fluss war am Sonntag recht matschig.",
           "An den Gemeinderat. Der Fußballplatz ist nach dem Regen bemerkenswert nass. Bedauerlicherweise hat niemand meinen Brief beantwortet. Überdies ist die Rechtschreibung auf den Aushängen bedauerlich. Die Äpfel sind dieses Jahr bemerkenswert klein.",
           "Der Weg am Fluss war am Sonntag ein bisschen matschig. Das Wetter war diese Woche ein bisschen nass.",
           "Die Äpfel sind dieses Jahr ein bisschen klein. Wohlgemerkt, Abstand zu den Stöcken, wenn ihr vorbeigeht. Der Chor klang beim letzten Gottesdienst ein bisschen gut. Jo, die Bienen sind jetzt ruhig. Das Wetter war diese Woche ein bisschen nass. Passt auf euch auf.",
           "Moin, Leute. Ehrlich, ich stehe jeden Tag um drei auf. Das Wetter war diese Woche bemerkenswert nass. Richtige Butter, richtiges Mehl, das ist das Geheimnis. Die Äpfel sind dieses Jahr bemerkenswert klein. Danke an alle, die am Stand geholfen haben!",
           "Ach du liebe Zeit. Das ist einfach zu viel verlangt. Die neuen Bänke auf der Wiese sind schrecklich bequem.",
           "Freundliche Grüße aus der Post. Ab Montag öffnet der Schalter um neun. Danke für Ihre Geduld mit der neuen Maschine. Die Bauarbeiten an der Hauptstraße sind recht langsam. Bitte schreiben Sie die Postleitzahl deutlich.",
           "Die Straßenlampen im Mühlweg sind bemerkenswert dunkel. Das Wetter war diese Woche bemerkenswert nass. Die Tombola im Frühjahr war bemerkenswert beliebt. Ich muss sagen, dass ich das bedauerlich finde. In der Tat habe ich dem Gemeinderat bereits zweimal geschrieben. Man kann solche Dinge nicht übersehen. Man kann nur auf Besserung hoffen.",
           "Bitte beachten Sie, dass die Waage geprüft wurde. Bitte schreiben Sie die Postleitzahl deutlich. Die neuen Bänke auf der Wiese sind schrecklich bequem. Ab Montag öffnet der Schalter um neun. Die Tombola im Frühjahr war schrecklich beliebt. Vielen Dank für Ihr Verständnis.",
           "Hallo Leute! Der Weg am Fluss war am Sonntag richtig matschig. Richtig schönes Backwetter. Der Ofen ist repariert, also gibt es wieder frischen Kuchen. Die neuen Bänke auf der Wiese sind richtig bequem. Ehrlich, ich stehe jeden Tag um drei auf. Gruß, und bis an der Theke!",
           "Offen gesagt, ich musste schreiben. Der neue Pfarrer ist schrecklich freundlich. Die neuen Parkschilder sind schrecklich schwer zu lesen. Glauben Sie mir, ich habe das alles schon gesehen. Die Straßenlampen im Mühlweg sind schrecklich dunkel. Ihre, von der Orgelempore.",
           "Schön, so viele von euch auf dem Markt zu sehen. Der Gemeindesaal war bei der Versammlung richtig kalt. Die Äpfel sind dieses Jahr richtig klein. Der Ofen ist repariert, also gibt es wieder frischen Kuchen. Schöne frische Brezeln für den Schulausflug, Leute. Ehrlich, kommt vorbei und probiert!",
           "Die Bienen kennen das Wetter besser als das Radio. Die Schlange in der Post war am Freitag ein bisschen lang.",
           "Frische Neuigkeiten aus der Backstube! Die Straßenlampen im Mühlweg sind richtig dunkel. Das Kirchendach ist richtig alt und braucht Reparaturen. Leute, der Pflaumenkuchen ist am Samstag zurück! Der Weg am Fluss war am Sonntag richtig matschig. Ehrlich, der Markt war richtig voll.",
           "Die Straßenlampen im Mühlweg sind schrecklich dunkel. Die Schlange in der Post war am Freitag schrecklich lang. Der Teich hinter der Schule ist diesen Herbst schrecklich voll.",
           "Hallo Leute! Dienstags backen wir für die Höfe, Leute. Die Äpfel sind dieses Jahr richtig klein. Der Ofen ist repariert, also gibt es wieder frischen Kuchen. Der Weg am Fluss war am Sonntag richtig matschig.",
           "Jo, kurze Notiz. Das Kirchendach ist ein bisschen alt und braucht Reparaturen. Schwarm im alten Birnbaum am Dienstag. Ich schätze, der Wind dreht heute Nacht.",
           "Der Chor klang beim letzten Gottesdienst richtig gut. Die neuen Bänke auf der Wiese sind richtig bequem. Gruß, und bis an der Theke!",
           "Schön, so viele von euch auf dem Markt zu sehen. Der Fußballplatz ist nach dem Regen richtig nass. Schönen Tag euch allen!",
           "Bitte beachten Sie: Der Teich hinter der Schule ist diesen Herbst richtig voll. Ab nächster Woche gibt es Briefmarken auch im Laden. Die Post dankt Ihnen.",
           "Hinweis an alle Kunden. Die neuen Bänke auf der Wiese sind recht bequem. Der Bücherbus war am Mittwoch recht voll. Der Chor klang beim letzten Gottesdienst recht gut.",
           "Moin, Leute. Die Schlange in der Post war am Freitag richtig lang. Die neuen Parkschilder sind richtig schwer zu lesen. Die Tombola im Frühjahr war richtig beliebt. Schönen Tag euch allen!",
           "Der Fußballplatz ist nach dem Regen bemerkenswert nass. Das Wetter war diese Woche bemerkenswert nass. Die Bauarbeiten an der Hauptstraße sind bemerkenswert langsam.",
           "An den Gemeinderat. Die Schlange in der Post war am Freitag bemerkenswert lang. Die Bauarbeiten an der Hauptstraße sind bemerkenswert langsam.",
           "Jo, kurze Notiz. Die Bienen mögen keinen lauten Motor. Das Wetter war diese Woche ein bisschen nass. Die Bienen kennen das Wetter besser als das Radio. Die neuen Parkschilder sind ein bisschen schwer zu lesen.",
           "Ein Wort von den Bienenstöcken. Die Bauarbeiten an der Hauptstraße sind ein bisschen langsam. Der Weg am Fluss war am Sonntag ein bisschen matschig. Wohlgemerkt, die Wiese ist kein Parkplatz. Ich schätze, wir kriegen dieses Jahr früh Frost. Die Tombola im Frühjahr war ein bisschen beliebt.",
           "Hallo Leute! Ehrlich, das neue Roggenbrot ist richtig lecker. Der neue Busfahrplan ist richtig verwirrend. Ehrlich, kommt vorbei und probiert!",
           "Ach je, wo soll ich anfangen. Die Äpfel sind dieses Jahr schrecklich klein. Ich musste es einfach sagen. Der Gemeindesaal war bei der Versammlung schrecklich kalt. Offen gesagt spiele ich besser, als sie es verdienen. Einfach furchtbar, das alles.",
           "Der Teich hinter der Schule ist diesen Herbst schrecklich voll. Der Bücherbus war am Mittwoch schrecklich voll. Offen gesagt ist es manchen Leuten einfach egal. Der neue Pfarrer ist schrecklich freundlich.",
           "Ach du liebe Zeit. Die Bauarbeiten an der Hauptstraße sind schrecklich langsam. Die Tombola im Frühjahr war schrecklich beliebt. Offen gesagt sind die Gesangbücher schrecklich abgenutzt. Der Fußballplatz ist nach dem Regen schrecklich nass.",
           "Sehr geehrte Redaktion, Die Schlange in der Post war am Freitag bemerkenswert lang. Der Gemeindesaal war bei der Versammlung bemerkenswert kalt. Das Wetter war diese Woche bemerkenswert nass. Überdies ist die Rechtschreibung auf den Aushängen bedauerlich. Es ist überdies eine Frage des Anstands. Mit freundlichen Grüßen.",
           "Freundliche Grüße aus der Post. Bitte lassen Sie keine Pakete vor der Tür stehen. Das Kirchendach ist recht alt und braucht Reparaturen. Bitte beachten Sie die neuen Öffnungszeiten. Die Straßenlampen im Mühlweg sind recht dunkel. Entsprechend schließt der Schalter am Samstag früher.",
           "Der Bücherbus war am Mittwoch richtig voll. Der Fußballplatz ist nach dem Regen richtig nass. Ehrlich, der Markt war richtig voll. Die neuen Bänke auf der Wiese sind richtig bequem. Der Ofen ist repariert, also gibt es wieder frischen Kuchen. Schönen Tag euch allen!",
           "Der Weg am Fluss war am Sonntag schrecklich matschig. Ach je, die Blumen am Altar waren einfach furchtbar. Offen gesagt sind die Gesangbücher schrecklich abgenutzt. Ach je, die Sakristeitür quietscht wieder. Die Tombola im Frühjahr war schrecklich beliebt. Ihre, von der Orgelempore.",
           "Bitte beachten Sie: Bitte beachten Sie die neuen Öffnungszeiten. Der neue Busfahrplan ist bemerkenswert verwirrend. Entsprechend schließt der Schalter am Samstag früher. Der Weg am Fluss war am Sonntag bemerkenswert matschig. Das Kirchendach ist bemerkenswert alt und braucht Reparaturen.",
           "Richtige Butter, richtiges Mehl, das ist das Geheimnis. Der neue Pfarrer ist richtig freundlich. Ehrlich, ich stehe jeden Tag um drei auf. Der Ofen ist repariert, also gibt es wieder frischen Kuchen.",
           "Bitte beachten Sie: Der Chor klang beim letzten Gottesdienst recht gut. Das Kirchendach ist recht alt und braucht Reparaturen. Die Post dankt Ihnen.",
           "Liebe Nachbarn, Die Schlange in der Post war am Freitag recht lang. Der neue Pfarrer ist recht freundlich. In der Tat verdient die Angelegenheit sorgfältige Aufmerksamkeit.",
           "Das Kirchendach ist recht alt und braucht Reparaturen. Danke an alle, die am Stand geholfen haben! Ehrlich, ich stehe jeden Tag um drei auf. Gruß, und bis an der Theke!",
           "Der Fußballplatz ist nach dem Regen bemerkenswert nass.",
           "Offen gesagt, ich musste schreiben. Der Chor klang beim letzten Gottesdienst schrecklich gut. Die neuen Parkschilder sind schrecklich schwer zu lesen. Die neuen Bänke auf der Wiese sind schrecklich bequem. Einfach furchtbar, das alles.",
           "Ach du liebe Zeit. Der Weg am Fluss war am Sonntag ein bisschen matschig. Glauben Sie mir, ich habe das alles schon gesehen. Einfach furchtbar, das alles.",
           "Das Wetter war diese Woche richtig nass.",
           "Überdies ist die Rechtschreibung auf den Aushängen bedauerlich. Ich muss sagen, ich hatte vom Gemeinderat Besseres erwartet. Die Bauarbeiten an der Hauptstraße sind bemerkenswert langsam. Ich muss sagen, dass ich das bedauerlich finde. Man kann nur auf Besserung hoffen.",
           "Die Bauarbeiten an der Hauptstraße sind recht langsam. Bitte beachten Sie, dass Pakete eine Absenderadresse brauchen. Entsprechend schließt der Schalter am Samstag früher. Das Kirchendach ist recht alt und braucht Reparaturen. Bitte halten Sie die Schlange links. Der neue Pfarrer ist recht freundlich.",
           "Es ist überdies eine Frage des Anstands. Der Gemeindesaal war bei der Versammlung recht kalt.",
           "Ein Wort von den Bienenstöcken. Die Bauarbeiten an der Hauptstraße sind bemerkenswert langsam. Die neuen Parkschilder sind bemerkenswert schwer zu lesen. Ich schätze, der Wind dreht heute Nacht. Das wär's erst mal.",
           "An den Gemeinderat. Die neuen Parkschilder sind bemerkenswert schwer zu lesen. Ich muss sagen, dass ich das bedauerlich finde. Die Karten für das Erntedankessen sind dieses Jahr bemerkenswert teuer. Der Teich hinter der Schule ist diesen Herbst bemerkenswert voll.",
           "Die neuen Parkschilder sind schrecklich schwer zu lesen. Die neuen Bänke auf der Wiese sind schrecklich bequem. Die Schlange in der Post war am Freitag schrecklich lang. Ich muss sagen, der Lesekreis war ein erheblicher Erfolg. Mit freundlichen Grüßen.",
           "Die Bauarbeiten an der Hauptstraße sind ein bisschen langsam. Die Äpfel sind dieses Jahr ein bisschen klein. Jo, die Bienen sind jetzt ruhig. Die Bienen mögen keinen lauten Motor. Honig steht wie immer am Tor.",
           "Moin, Leute. Ehrlich, der Markt war richtig voll. Dienstags backen wir für die Höfe, Leute. Der Gemeindesaal war bei der Versammlung ein bisschen kalt. Der Ofen ist repariert, also gibt es wieder frischen Kuchen.",
           "Das Wetter war diese Woche schrecklich nass. Die neuen Bänke auf der Wiese sind schrecklich bequem. Ab Montag öffnet der Schalter um neun. Bitte lassen Sie keine Pakete vor der Tür stehen. Vielen Dank für Ihr Verständnis.",
           "Bitte beachten Sie: Die Straßenlampen im Mühlweg sind richtig dunkel. Die Karten für das Erntedankessen sind dieses Jahr richtig teuer. Bitte beachten Sie, dass Pakete eine Absenderadresse brauchen. Die Tombola im Frühjahr war richtig beliebt. Bitte planen Sie entsprechend.",
           "Der Weg am Fluss war am Sonntag recht matschig. Bitte beachten Sie, dass die Waage geprüft wurde. Die Tombola im Frühjahr war recht beliebt. Der Fußballplatz ist nach dem Regen recht nass. Bitte planen Sie entsprechend.",
           "Hinweis an alle Kunden. Die neuen Bänke auf der Wiese sind schrecklich bequem. Die Post dankt Ihnen.",
           "Frische Neuigkeiten aus der Backstube! Dienstags backen wir für die Höfe, Leute. Der Fußballplatz ist nach dem Regen richtig nass. Richtig schönes Backwetter. Die Straßenlampen im Mühlweg sind richtig dunkel. Der Weg am Fluss war am Sonntag richtig matschig.",
           "Ein Wort von den Bienenstöcken. Ich schätze, der Wind dreht heute Nacht. Die Tombola im Frühjahr war ein bisschen beliebt. Schwarm im alten Birnbaum am Dienstag. Die neuen Parkschilder sind ein bisschen schwer zu lesen. Passt auf euch auf.",
           "Ach je, was für ein furchtbares Theater. Der Gemeindesaal war bei der Versammlung schrecklich kalt. Die Karten für das Erntedankessen sind dieses Jahr schrecklich teuer. Das Kirchendach ist schrecklich alt und braucht Reparaturen. Offen gesagt spiele ich besser, als sie es verdienen. Ihre, von der Orgelempore.",
           "Ein Wort von den Bienenstöcken. Ich schätze, der Wind dreht heute Nacht. Wohlgemerkt, Abstand zu den Stöcken, wenn ihr vorbeigeht. Die Bienen mögen keinen lauten Motor. Das Wetter war diese Woche ein bisschen nass. Die Äpfel sind dieses Jahr ein bisschen klein.",
           "Das ist einfach zu viel verlangt. Offen gesagt ist es manchen Leuten einfach egal. Der Weg am Fluss war am Sonntag schrecklich matschig. Ihre, von der Orgelempore.",
           "Sehr geehrte Redaktion, Man würde etwas mehr Rücksicht erwarten. Die Straßenlampen im Mühlweg sind richtig dunkel.",
           "Ehrlich, nichts geht über frisches Brot. Dienstags backen wir für die Höfe, Leute. Richtig schönes Backwetter. Der neue Busfahrplan ist richtig verwirrend. Gruß, und bis an der Theke!",
           "Die Tombola im Frühjahr war schrecklich beliebt. Offen gesagt sind die Gesangbücher schrecklich abgenutzt. Das ist einfach zu viel verlangt. Der Chor war schrecklich verstimmt, glauben Sie mir. Der Bücherbus war am Mittwoch schrecklich voll.",
           "Offen gesagt, ich musste schreiben. Es war einfach furchtbar anzusehen. Der Fußballplatz ist nach dem Regen schrecklich nass. Der Chor klang beim letzten Gottesdienst schrecklich gut. Ich musste es einfach sagen.",
           "Die Straßenlampen im Mühlweg sind schrecklich dunkel. Richtige Butter, richtiges Mehl, das ist das Geheimnis. Ehrlich, nichts geht über frisches Brot. Die Karten für das Erntedankessen sind dieses Jahr schrecklich teuer. Der Gemeindesaal war bei der Versammlung schrecklich kalt.",
           "Ich muss sagen, dass ich das bedauerlich finde. Der neue Busfahrplan ist schrecklich verwirrend. Der Chor klang beim letzten Gottesdienst schrecklich gut. Überdies grüßen die Kinder ihre Älteren nicht mehr. In der Tat muss man sagen, dass die Maßstäbe gesunken sind. Die neuen Bänke auf der Wiese sind schrecklich bequem. Man kann nur auf Besserung hoffen.",
           "Offen gesagt ist es manchen Leuten einfach egal. Offen gesagt spiele ich besser, als sie es verdienen. Der Bücherbus war am Mittwoch schrecklich voll. Das ist einfach zu viel verlangt.",
           "Die Tombola im Frühjahr war bemerkenswert beliebt. Der Weg am Fluss war am Sonntag bemerkenswert matschig.",
           "Entsprechend gehen späte Pakete am nächsten Tag hinaus. Ab Montag öffnet der Schalter um neun. Die Äpfel sind dieses Jahr recht klein.",
           "Bitte beachten Sie: Der Bücherbus war am Mittwoch recht voll. Der Teich hinter der Schule ist diesen Herbst recht voll. Bitte lassen Sie keine Pakete vor der Tür stehen. Der neue Pfarrer ist recht freundlich. Bitte bringen Sie entsprechend passendes Kleingeld mit.",
           "Frische Neuigkeiten aus der Backstube! Ehrlich, nichts geht über frisches Brot. Leute, bestellt euer Erntebrot früh! Der Fußballplatz ist nach dem Regen richtig nass. Richtig schönes Backwetter. Die neuen Bänke auf der Wiese sind richtig bequem. Gruß, und bis an der Theke!",
           "Der Ofen ist repariert, also gibt es wieder frischen Kuchen. Der Gemeindesaal war bei der Versammlung richtig kalt. Die Karten für das Erntedankessen sind dieses Jahr richtig teuer. Der Bücherbus war am Mittwoch richtig voll. Schönen Tag euch allen!",
           "Ein Wort von den Bienenstöcken. Wohlgemerkt, die Bienenwiese bleibt wild. Die Straßenlampen im Mühlweg sind bemerkenswert dunkel. Die Bienen mögen keinen lauten Motor. Passt auf euch auf.",
           "Glauben Sie mir, die Orgel muss gestimmt werden. Das Wetter war diese Woche schrecklich nass. Das ist einfach zu viel verlangt. Die Kerzen waren dieses Jahr schrecklich teuer. Der Chor klang beim letzten Gottesdienst schrecklich gut.",
           "Bitte beachten Sie: Bitte halten Sie die Schlange links. Die neuen Bänke auf der Wiese sind recht bequem.",
           "Moin zusammen. Der Honig ist gut dieses Jahr, schätze ich. Das Wetter war diese Woche ein bisschen nass. Honig steht wie immer am Tor.",
           "Hinweis an alle Kunden. Das Wetter war diese Woche recht nass. Die Schlange in der Post war am Freitag recht lang. Die Äpfel sind dieses Jahr recht klein. Die Post dankt Ihnen.",
           "Liebe Nachbarn, Ich muss sagen, ich hatte vom Gemeinderat Besseres erwartet. Der neue Busfahrplan ist bemerkenswert verwirrend. In der Tat verdient die Angelegenheit sorgfältige Aufmerksamkeit. Ich verbleibe, wie stets, zu Ihren Diensten.",
           "Ach je, wo soll ich anfangen. Glauben Sie mir, die Orgel muss gestimmt werden. Der neue Busfahrplan ist schrecklich verwirrend. Der Chor war schrecklich verstimmt, glauben Sie mir. Offen gesagt spiele ich besser, als sie es verdienen.",
           "Hallo Leute! Ehrlich, das neue Roggenbrot ist richtig lecker. Leute, bestellt euer Erntebrot früh! Schöne frische Brezeln für den Schulausflug, Leute. Die Karten für das Erntedankessen sind dieses Jahr richtig teuer. Ehrlich, kommt vorbei und probiert!",
           "Wohlgemerkt, die Wiese ist kein Parkplatz. Die Tombola im Frühjahr war ein bisschen beliebt. Der Bücherbus war am Mittwoch ein bisschen voll. Die Bienen mögen keinen lauten Motor. Ich schätze, wir kriegen dieses Jahr früh Frost. Honig steht wie immer am Tor.",
           "Freundliche Grüße aus der Post. Entsprechend schließt der Schalter am Samstag früher. Die neuen Parkschilder sind recht schwer zu lesen. Ab nächster Woche gibt es Briefmarken auch im Laden. Bitte lassen Sie keine Pakete vor der Tür stehen.",
           "Bitte beachten Sie: Der Teich hinter der Schule ist diesen Herbst recht voll. Der Chor klang beim letzten Gottesdienst recht gut. Die Post dankt Ihnen.",
           "Die neuen Parkschilder sind ein bisschen schwer zu lesen.",
           "Die Äpfel sind dieses Jahr recht klein. Die Schlange in der Post war am Freitag recht lang. Ab Montag öffnet der Schalter um neun.",
           "Hallo Leute! Richtig schönes Backwetter. Die Straßenlampen im Mühlweg sind richtig dunkel. Gruß, und bis an der Theke!",
           "Moin, Leute. Danke an alle, die am Stand geholfen haben! Der Bücherbus war am Mittwoch richtig voll. Ehrlich, nichts geht über frisches Brot.",
           "In der Tat verdient die Angelegenheit sorgfältige Aufmerksamkeit. Das Kirchendach ist bemerkenswert alt und braucht Reparaturen. Der neue Busfahrplan ist bemerkenswert verwirrend.",
           "Hinweis an alle Kunden. Die Straßenlampen im Mühlweg sind recht dunkel. Die Karten für das Erntedankessen sind dieses Jahr recht teuer. Das Wetter war diese Woche recht nass. Bitte lassen Sie keine Pakete vor der Tür stehen. Ab Dezember brauchen Einschreiben einen Ausweis.",
           "Der Bücherbus war am Mittwoch schrecklich voll. Das ist einfach zu viel verlangt. Die Bauarbeiten an der Hauptstraße sind schrecklich langsam. Der Weg am Fluss war am Sonntag schrecklich matschig.",
           "Frische Neuigkeiten aus der Backstube! Das Wetter war diese Woche recht nass. Die Bauarbeiten an der Hauptstraße sind recht langsam. Gruß, und bis an der Theke!",
           "Ach du liebe Zeit. Die Bauarbeiten an der Hauptstraße sind schrecklich langsam. Ich musste es einfach sagen. Ach je, die Sakristeitür quietscht wieder. Die Straßenlampen im Mühlweg sind schrecklich dunkel. Die Tombola im Frühjahr war schrecklich beliebt. Glauben Sie mir, das ist noch nicht das Ende.",
           "Der Gemeindesaal war bei der Versammlung richtig kalt. Das Wetter war diese Woche richtig nass.",
           "Moin zusammen. Jo, die Bienen sind jetzt ruhig. Die Äpfel sind dieses Jahr ein bisschen klein. Ich schätze, die Stöcke brauchen ein neues Dach. Wohlgemerkt, Abstand zu den Stöcken, wenn ihr vorbeigeht.",
           "Bitte beachten Sie: Ab nächster Woche gibt es Briefmarken auch im Laden. Der Bücherbus war am Mittwoch ein bisschen voll. Ab Dezember brauchen Einschreiben einen Ausweis.",
           "Moin, Leute. Richtige Butter, richtiges Mehl, das ist das Geheimnis. Der Weg am Fluss war am Sonntag bemerkenswert matschig.",
           "Ich muss sagen, der Lesekreis war ein erheblicher Erfolg. Der Bücherbus war am Mittwoch bemerkenswert voll. In der Tat muss man sagen, dass die Maßstäbe gesunken sind. Der neue Busfahrplan ist bemerkenswert verwirrend. Das Wetter war diese Woche bemerkenswert nass.",
           "Freundliche Grüße aus der Post. Danke für Ihre Geduld mit der neuen Maschine. Bitte beachten Sie, dass Pakete eine Absenderadresse brauchen. Der Bücherbus war am Mittwoch recht voll. Der neue Busfahrplan ist recht verwirrend.",
           "Moin zusammen. Wohlgemerkt, Abstand zu den Stöcken, wenn ihr vorbeigeht. Der Honig ist gut dieses Jahr, schätze ich. Die neuen Parkschilder sind recht schwer zu lesen. Die Karten für das Erntedankessen sind dieses Jahr recht teuer.",
           "Man kann solche Dinge nicht übersehen. Der Fußballplatz ist nach dem Regen bemerkenswert nass. Der Chor klang beim letzten Gottesdienst bemerkenswert gut.",
           "Liebe Nachbarn, Man hofft, dass die Vernunft siegt. Der Gemeindesaal war bei der Versammlung bemerkenswert kalt. In meinen vierzig Jahren an der Schule habe ich so etwas nie gesehen. Mit freundlichen Grüßen.",
           "Bitte beachten Sie: Bitte benutzen Sie während der Arbeiten die Seitentür. Bitte beachten Sie, dass Pakete eine Absenderadresse brauchen. Die Tombola im Frühjahr war ein bisschen beliebt.",
           "Moin zusammen. Die Schlange in der Post war am Freitag ein bisschen lang. Der Fußballplatz ist nach dem Regen ein bisschen nass. Die Äpfel sind dieses Jahr ein bisschen klein. Das wär's erst mal.",
           "An den Gemeinderat. Der Teich hinter der Schule ist diesen Herbst bemerkenswert voll. Die Äpfel sind dieses Jahr bemerkenswert klein. In der Tat habe ich dem Gemeinderat bereits zweimal geschrieben. Ich verbleibe, wie stets, zu Ihren Diensten.",
           "Ach du liebe Zeit. Der Gemeindesaal war bei der Versammlung schrecklich kalt. Die Schlange in der Post war am Freitag schrecklich lang. Die Straßenlampen im Mühlweg sind schrecklich dunkel. Der Chor war schrecklich verstimmt, glauben Sie mir. Ihre, von der Orgelempore.",
           "Ach je, die Sakristeitür quietscht wieder. Ach je, die Blumen am Altar waren einfach furchtbar. Der Bücherbus war am Mittwoch schrecklich voll. Das Wetter war diese Woche schrecklich nass. Der neue Busfahrplan ist schrecklich verwirrend. Ihre, von der Orgelempore.",
           "Ein Wort von den Bienenstöcken. Ich schätze, wir kriegen dieses Jahr früh Frost. Die neuen Bänke auf der Wiese sind ein bisschen bequem. Ich schätze, die Stöcke brauchen ein neues Dach.",
           "Offen gesagt, ich musste schreiben. Die Karten für das Erntedankessen sind dieses Jahr schrecklich teuer. Ich musste es einfach sagen. Der Weg am Fluss war am Sonntag schrecklich matschig. Offen gesagt hört niemand auf die Organistin.",
           "Der Gemeindesaal war bei der Versammlung richtig kalt. Die Bauarbeiten an der Hauptstraße sind richtig langsam. Jo, der Klee war gut. Wohlgemerkt, die Bienenwiese bleibt wild. Das Kirchendach ist richtig alt und braucht Reparaturen. Honig steht wie immer am Tor.",
           "Die neuen Parkschilder sind bemerkenswert schwer zu lesen. Der Chor klang beim letzten Gottesdienst bemerkenswert gut.",
           "Liebe Nachbarn, Die neuen Parkschilder sind ein bisschen schwer zu lesen. Der Fußballplatz ist nach dem Regen ein bisschen nass. Man würde etwas mehr Rücksicht erwarten. Die Tombola im Frühjahr war ein bisschen beliebt. Überdies ist die Rechtschreibung auf den Aushängen bedauerlich. Mit freundlichen Grüßen.",
           "Die Schlange in der Post war am Freitag richtig lang. Richtige Butter, richtiges Mehl, das ist das Geheimnis. Ehrlich, das neue Roggenbrot ist richtig lecker. Frische Brötchen jeden Morgen ab sechs, Leute. Gruß, und bis an der Theke!",
           "In der Tat habe ich dem Gemeinderat bereits zweimal geschrieben. Der Chor klang beim letzten Gottesdienst bemerkenswert gut. Die Karten für das Erntedankessen sind dieses Jahr bemerkenswert teuer. Das Wetter war diese Woche bemerkenswert nass. Man kann solche Dinge nicht übersehen.",
           "An den Gemeinderat. In der Tat habe ich dem Gemeinderat bereits zweimal geschrieben. Der Teich hinter der Schule ist diesen Herbst bemerkenswert voll. Die Straßenlampen im Mühlweg sind bemerkenswert dunkel. Überdies ist die Rechtschreibung auf den Aushängen bedauerlich. Ich muss sagen, der Lesekreis war ein erheblicher Erfolg. Der neue Pfarrer ist bemerkenswert freundlich. Mit freundlichen Grüßen.",
           "Der Bücherbus war am Mittwoch ein bisschen voll. Der Chor klang beim letzten Gottesdienst ein bisschen gut. Bitte halten Sie die Schlange links. Bitte benutzen Sie während der Arbeiten die Seitentür. Das Wetter war diese Woche ein bisschen nass. Vielen Dank für Ihr Verständnis.",
           "Ich schätze, die Stöcke brauchen ein neues Dach. Der Chor klang beim letzten Gottesdienst ein bisschen gut. Die neuen Bänke auf der Wiese sind ein bisschen bequem. Das wär's erst mal.",
           "Hinweis an alle Kunden. Die Straßenlampen im Mühlweg sind recht dunkel. Der Fußballplatz ist nach dem Regen recht nass. Ab Montag öffnet der Schalter um neun. Der neue Pfarrer ist recht freundlich.",
           "Der Gemeindesaal war bei der Versammlung ein bisschen kalt. Jo, die Bienen sind jetzt ruhig. Die Tombola im Frühjahr war ein bisschen beliebt. Die neuen Parkschilder sind ein bisschen schwer zu lesen. Honig steht wie immer am Tor.",
           "Die neuen Parkschilder sind schrecklich schwer zu lesen. Die Tombola im Frühjahr war schrecklich beliebt. Ach je, was für ein furchtbares Theater. Ihre, von der Orgelempore.",
           "Der Bücherbus war am Mittwoch bemerkenswert voll. Die Schlange in der Post war am Freitag bemerkenswert lang. Überdies grüßen die Kinder ihre Älteren nicht mehr.",
           "Ach je, wo soll ich anfangen. Der Chor war schrecklich verstimmt, glauben Sie mir. Das Wetter war diese Woche schrecklich nass.",
           "Jo, kurze Notiz. Der neue Pfarrer ist ein bisschen freundlich. Jo, die Bienen sind jetzt ruhig. Wohlgemerkt, die Wiese ist kein Parkplatz. Honig steht wie immer am Tor.",
           "Ich schätze, die Stöcke brauchen ein neues Dach. Der Chor klang beim letzten Gottesdienst ein bisschen gut. Die Karten für das Erntedankessen sind dieses Jahr ein bisschen teuer. Wohlgemerkt, Abstand zu den Stöcken, wenn ihr vorbeigeht. Honig steht wie immer am Tor.",
           "Offen gesagt, ich musste schreiben. Ach je, die Sakristeitür quietscht wieder. Das Kirchendach ist schrecklich alt und braucht Reparaturen. Glauben Sie mir, das ist noch nicht das Ende.",
           "Die Straßenlampen im Mühlweg sind bemerkenswert dunkel. Überdies ist die Rechtschreibung auf den Aushängen bedauerlich. Bedauerlicherweise hat niemand meinen Brief beantwortet.",
           "Bitte beachten Sie: Die neuen Bänke auf der Wiese sind recht bequem. Ab nächster Woche gibt es Briefmarken auch im Laden. Die Tombola im Frühjahr war recht beliebt. Die Post dankt Ihnen."],
})

# The little words every writer uses, one list per language.
stop_words = {
    "en": ["a", "about", "after", "again", "all", "already", "also", "am", "an", "and", "any", "are", "as", "at", "be", "been", "before", "but", "by", "can", "cannot", "could", "did", "do", "does", "done", "during", "each", "either", "every", "everybody", "everyone", "for", "from", "get", "gets", "go", "goes", "got", "had", "has", "have", "he", "her", "here", "hers", "herself", "him", "his", "how", "i", "if", "in", "into", "is", "it", "its", "just", "like", "me", "more", "most", "much", "my", "no", "nobody", "not", "now", "of", "off", "on", "one", "only", "or", "other", "others", "our", "ours", "out", "over", "per", "she", "should", "since", "so", "some", "such", "than", "that", "the", "their", "theirs", "them", "then", "there", "these", "they", "this", "those", "to", "too", "until", "up", "us", "very", "was", "we", "were", "what", "when", "where", "which", "while", "who", "why", "will", "with", "would", "yet", "you", "your", "yours"],
    "de": ["aber", "alle", "allem", "allen", "aller", "alles", "als", "also", "am", "an", "ans", "auch", "auf", "aus", "bei", "beim", "bin", "bis", "bist", "da", "dann", "das", "dass", "dem", "den", "der", "des", "die", "dies", "diese", "diesem", "diesen", "dieser", "dieses", "doch", "dort", "du", "durch", "ein", "eine", "einem", "einen", "einer", "eines", "er", "es", "etwas", "euch", "euer", "eure", "für", "hat", "hatte", "hatten", "haben", "hier", "ich", "ihm", "ihn", "ihnen", "ihr", "ihre", "ihrem", "ihren", "ihrer", "ihres", "im", "in", "ist", "jede", "jedem", "jeden", "jeder", "jedes", "jetzt", "kann", "kein", "keine", "keinen", "man", "mein", "meine", "meinen", "mich", "mir", "mit", "nach", "nicht", "nichts", "noch", "nur", "ob", "oder", "schon", "sehr", "sein", "seine", "sich", "sie", "sind", "so", "solche", "soll", "sollte", "um", "und", "uns", "unser", "unter", "vom", "von", "vor", "war", "waren", "was", "weil", "wenn", "wer", "wie", "wieder", "wir", "wird", "wo", "zu", "zum", "zur", "über"],
}

_POSTED = {"1": "2026-09-17", "2": "2026-10-01", "3": "2026-09-24", "4": "2026-10-15", "5": "2026-09-10", "6": "2026-10-29", "7": "2026-10-22", "8": "2026-10-08", "9": "2026-10-22", "10": "2026-11-05", "11": "2026-11-12", "12": "2026-10-01"}
_COPYCAT, _WRITER, _COPYCAT_BY = 7, "Hollmann", "Lerch"
_THEO_TEST_SIZE, _THEO_SEED = 0.25, 52
_STANDARD = 0.9


def _unpack(data):
    return _json.loads(_zlib.decompress(_base64.b64decode(data)).decode())


_TEST_ENVELOPES = _unpack((
    "eNqllr9O40AQxl9l5CpI2N6Z9frPdQGDkIgpoKBIUuRyvgQJjOSAeBweg4bqeLGbdZy1sS1kx501xX77/b6ZWc/nVpLDpQM3q6d0"
    "kU2fYJpt0hwQXVpkMgwI4T7N/qSPv1fr7SKbR2q5yO4vbuKL2dn0/Aok/PsAJEdIh3z9LXxbBNYpWCSIP6WNZC1PYW7FOdwO1TEV"
    "1uHzFB9mS2SNX54oNcraXiPJdzA9iCRfn9vHt3QDQS8nEzwB9F2+EF+8MoA2+sbA9fGgSMORwhHYDQptKQ4mIDnoXD/k6+1mtdul"
    "gP058XGeTQUnrEnompEYkfnEOwEhXRE2UIUcd9vCwBiwYBM53FOkmpyKsEVk8jAm7tbb10JE9aKEJaWIb1xQqrmI6i5uRzQTCddr"
    "EOIERNWps0G3byBC+QMilAbRsHFoIdK8lUYkydgoauMRESMiFxsDh2gTdUzz7IHPyvTxsv+8UegI1T1vyqbQeLg6EpJXbiW+c6Qh"
    "qdpW0rX25hsY9UQypI6dJKqlOq6L0BFBN6CALVQ5JMNyaPeR4O4vRi2qota1SsIs1/g5/7t7yVdf7ymQ7L2SuJP2zaTqIdRNxMc2"
    "034p8cRh98RhfWfMxqOiQKMyRsqaUYjH7W5CVzU6StWfhnjkK4f+T78D/pFPRHt7c7hh0VLy23MddnRtz3e0wUl1vXGcynL5H1v0"
    "lRI="
))

_SEALED = _unpack((
    "eNqlXEuS2zi23QrSk54ocgE9c3b5k227ymFntOO9ihpAIiSyRBJqELSsHPca3uhF1KTW4FHNtLE+5wKkSEmUSHlSLmcSIHA/5577"
    "oX/99cVbm+eFLssXM/Xil1QlRruZsuF/7tWjqrJik+9UqhPlrar0TmX+Xj2lRi2t9XOd52qT+UWqsko5U2i31nM8vzVe6aU3Tnk8"
    "6nRWhkWl2ap5XSmfFcbjSXO0bmHLZV1l5epe/YQTqMLM1DbV2EwlzuhkWecKD1RhN73Z5Aabpdhkx8e1M93dqgLnu+fVXuKESa3y"
    "zMyN+l/DOzziRwW28kZhD5OVS42fVHplSr7cqdf1/g9ecJNr/4xzelXyicQU6pPBU2puCuPWpqy2xvGXPBYXlqY26qGuljp1WFzK"
    "2v7DX43bZs6ZMrlXPNvvvKeu1HL/l+NZcEm3SCFfh7PhqhqixOaZUfv/bJYmh17KRCWZqfD7f+I9R/uvc2xy/+K3mfr1xXuDrSiE"
    "D1gzE4UUEKXdUvalpWwXkN0GUgti9baY21yrXOPc1cZBHXI4reaZVxu7qfNgHM4s1raUHbc8j69dCXXYMlul0UrybO6024nSD3vg"
    "bzuFlV9MUpoq0bt7xcOpFIfa2VqtrGjti03zldzLz3hZ9YUXFnGuKaSPOLJoJ4jmKZ47K9Rrt/8r/Z1y2eog0HlWVYtUtEYriAaA"
    "H+3/9M+QfgLFfRGhOpN6lZoahvEzFO6DUh/2f2G5C/eApRU4sfdbi01623+FQ93jZDAspeulMjWewP9EZXT9rWPhxlHsONuq8ZRj"
    "wcEAXEajPiO7R09VRlf11sKu8VLsp6uo0q9ZnsOy4cdw2N52C5vjzrUoOZiG8eJ/Q77/Ofy0cceZ4pZ2yd81nibWjBW4q8p4ffhW"
    "2frVBUlChLSpnIuCIH/CWanvxj+fa9wF9g8HgmetonLewEigO1Npncumc5OJRv9lXKWLIq9xu+7ma51fg4BX8a+tJ8JGaMA5ICcq"
    "853TZRZ86+ViYV0CweW74GILW5fEv0Vu6aNQdS5q+6zhJaK1dzgxodJleD+XbGzlFzbB2lweD6pbpDyAcpYyBlhqPOoUtaZhraUx"
    "CRF0ozMXUdFni7XxwBIb0DfV7quhJ9ebjYkYGTYx3zYAjOyrOUBoB6ZNCTVVKjr4yhlYd2fxwhZ4g4A4MaxzfYCyhpsK9GlgVyKG"
    "8ar0wBJDJ0moC3jh/g8vWvq8gF1SWLCFz7qovF6pJT2YoPcA4zBBeRnOBPszggUfIS2gnH/WaY5dak/FBoN5lzl5jZa45IlTcGm8"
    "QtV4N/yq5t8/QWiO2hDDxI7vtPN4gWAwVf3KQYOJLtemqvDzE8gN23qgfcRmAn8J+/4TS8T5A6gQs2RxWDA3/65N0VyMUoq3Mh0J"
    "RQt7gIUlGi+gBB9h4QYI/giVQmc0HJ4XvtkY3CLLld9mC7w9p38SG0pV7GgLficKhgV7eR4StTbHZqWBM8Hqt/LjPFubgxEwKBAZ"
    "qmwFZD8KrzAsQQbXqBjv4o2f8IZUI9BmMVw27glp4/bQI6zzeWsyhGe1MlQt43IZDosnCaOZcc/ZSgRNuysbQ6lzc9i8ssp4wlkJ"
    "8WEnkza6DKpggMD2Wc7FooJ+mMTv8CdBBU5tmoD5WudrXueqJ2yc3Rx7wnv71QgKq8oYHhBovyM+Mq5F0VOCBvjzMayf19Aj4CVu"
    "t8xt7QgiWmBddGUWjgu+GDXXa9O69lK7Qs71VEsoqGb4Vb6OQLCBo6r5LlCwjEqmqOJbijpJAiDBJwBHEpDG2DDk7qGYxoqhkv33"
    "csabEpgRarBnE/RE+x9wW08ZR/V8CjuQIoV7xy0h4Q8mzQPM0m355xusyYoyq0StJaGhggyAcCU4h4vOinO/3X9fIuy8Z9wOQeGL"
    "WRFQXudA+CbSfLZlSXRpblFoT/tYHWl+mpy3JiBiivPOaRtRxCTBAqxbY9attvNgIM0ivgLvkpD7j9QgXtF26JI7W2Lv1IKL5BuT"
    "tH7rEYLu1Fv8FgAIuIX5GYkF3jFC30VNjpcVjv3FUBUiJUE49QXh2LRiCtw2Kk5I03e8XT1g762s5C5iMKUEyMDWKG/Pg61MavMl"
    "TkHHLe/Uq9QRrGdqbYsCZNg6xmtiMyQ3h+fjEtPY0gKvYSqwlV813GYwvg0x3HZlS3LPZzrtc2fynBEkiLEG8Ea1aKJbN6h0WUon"
    "tAxy2+7zLbUdlb50V4qCj9KFz9i+UFkAPfKNDTXggX4dTwAm6W9ixI0KopmutDdnCUzIAAb4C616x6dW1iYHrc3aZINbBlykQvje"
    "0m5F5gCicOCCkZ4YlrlyruuCdtj4A4+7SGOeFXWAXz9Zd5459Kj9ZQIBkb9l5iPrVrXvanXWJhqqJSnb/Z/ubyCGDo8jEJ4L+GLy"
    "pUE2NUdIAOgMo3onLB8j+9TE+5Gc2Avflxj0qJaS3KWyAtHPx1D3KBtkAH8cgIg1o/IR52CVxn0FDRHFvJekm6kUSDQevobN/RDd"
    "IvQtqXVD8AOnl8hSBVYiUC2CFvvnDU14HutxO1BNuG9GuAWXnjF8PQoTCZZkTpLrtybPLY0SZHhnYg5ArCeiJgAK/mZUyryxwlPS"
    "IPSWqLWug6QrD9rQta+LsvNCRJ/A0v5dZ0Amusb5CBV26gcoKRFYGPxzzZyJRv1PGxLjdzmcnmqCXU9NnJ8MBYzbECU7JE4iPF2k"
    "VG8h8mNnC+mfHABaeIDUGwr+u/HP4PR1MIrh4NXbrgNwTZB/7UyV0jEAB84WQYCI+m53dzYD3zRs7ST/nkYXTnLxlkYOZOKN/8Kj"
    "cMWsXbAEbWYKeR9uk/Gm6mdTZ6s1KDa1jJNT4ozTla/n5u5aAt4E/Jh8T2Rco9Lw5hUhBW+d+iOE5owL+Vp8ZOkMIEzyupOE+2fr"
    "med48Tm1AGKBBjUp8LALxeT11IdGZuMnnhQ3POJ6NyXRiGzlWvKEdTgM7UngtGbyVJFL0SAEbrISCVTVEC71jo+UUz0uJKRB2Tfk"
    "2UOsUXaN9dDJafG/mEWUwieDrQF3xYA8NkiYCZxyw8EIF3CuE9wm1SRbykndsYaCRYmFUiocVa+xctVWtvETWHEkP7Qd5HxLWujh"
    "DbmF+eMNcNX+9mcr3IEADIS8PlR2It70UmXDVanrz3oNGPHQNgUvQaSibhAIk4aJwphYeTNkhlQk7aN5z2vm9gjhvdfw6QlV7onM"
    "vweMLS9voXG0Dq8r43pl8wTIuhS7A2aTZD5RcD0C+RRKQ6CpGUJdrBCNsNcOMTw2Wqk1z1RhnbGB8nGrymd4BgRfeDsVRywWqdFK"
    "ym4JaLwZ9YldsKNXoTaw/2tuHEGH4jBYwYiKyKNeloKTJ9nMhMbGcPErPNire4XGhdRZQcYr2mgpGL4FzcAWlb9UjAkbnjD2azyx"
    "KdZM7HhcKoz1VhzXxVSvE/NyLiLmr6naz37/newAJmpKwBOOEDJ6pP3+eimm9+ID2x9NMofypldJ5q27NWcamdt8NrjtyuC/OM8n"
    "JBRrOsLtOc70BGQcJWqIRcsoIBHsQ3fPIBofLb6AROFOZ5C14U0trj5JKQp8ho5ZbCr68QcwW/Vewx87FCfJikseEJ86V44c5DhS"
    "amq4gQG2JDWoc5GFbkKw8A+6inc5TzGFc3QxWUDJO73/w5S8EfaAW32AV+Vbs+oylaTG+/MRRUZ5eqDEGPJFSQvu1Gv+MVPW8fyi"
    "n6Zpk1u9DM2ju7HNnZgdDBa/xuc1g7SqzVhaXnW5HPlW87KSKdyFP2ZwAVhxnoPLwGtDr2XurA+Nn7vbGjIxb2jqZpNynSGq1T7W"
    "YVk3FTARo8o1JfTYtFQl2QDzJj5DT3TQhqlYt8L7Q3XM12XLXU/yj14p8igDmVa4HNFGRhqFDLCydMTksJkE/UglQmyNEKn+J9St"
    "2vw6XCu3yxDDflmyKrxCwrhCXMkO7dg2DblXb3JdN/lIkblAmn5xK5OH0s6K5INaAJRGeBjMTE5KnjdWSke2pf+RwkvX/AEz4QLB"
    "1D/ToN9YnK5KBMh7m4fyCv4+kzYK0UBuaooN+NYp4r8LoLQCIekUMTps7rzHR8w94/EvK5K40nzzYkYzdhsI7sSVSmq2sQmR2g1N"
    "JJYeGhQFFsN7gaBt6YG07rondtLQl3NV7v9cpBX1F7S2yuaeDfoHBJ+l9M5Y2qBBF4g2yUnf7oN1dJhe0WUkjI2v5Ezu3YXmzkyg"
    "ka3BTj8wzgrcNRW4XlFlNChNqdbc2oN74+Ars1AFD5FZGr6pWZu7I8ItRUlNS+FwlG26AaNKkU1FM0iRU0EZ/0+sjSXBde2ewf/A"
    "d54nlgCloljZ9m4cPLhKIZvGe+jd+lBWIcZBXOBHhmkif1yS/A243IFrnhvgOZTcHyVwLxDnIB55FRyy09+/JybFGjxiSWnnNtmJ"
    "NLWwSawrdkQa6cqdL1n15/SOgkYf4zvPDqP8F3LIdQeLLnLjzpTAV8nhSilLIXMj0gFvYW3YHKFiuf8zFyt9WS/JlytdrGV27wqe"
    "HDUEBFeOWwFSIqPS8Pv+hMID2QUTa/gWCYhnhG5bBfghOCmJl+fUQUF3jjMLgk94uS5xjLDwgm0OTQ+OChr9xRI2PmRdPssFAYpP"
    "OhUDvjWC0QdXJaFvHPHYk0ax6J5XRjJ9GcEP7BJAkmYiGk0WLCX8eUjEBydCIzaHaVB101TH4QCH+Y1j8nx/At8tTWS89qQqaaxc"
    "MJGq5PUP4LyXJzvbgrnMdKpbhjTag/C5MI9Bc+wx4OvpiXCLvC6AeWuJn4wz3Zm2kKLYr1Q6lJN9I2jCRPh84BBBYZ2y6U1TxOPn"
    "fs8lHkJLlmCVhSnXtRghbbgze/Zcw3UW69At+WUZH2CT2pHbc+QRt2poSSjUNRotkaYu0h+bIf6xMd8zgXdkK39ynerc0O5JfB7Z"
    "mL+xTjRq0vZ0sn08FZk6wnCazWVVM2lNoXL8sT8uezSYPo3P/NjUwmlyFXlfyTgqsBUyb7bHzxWYb+pXf2iLx/L8BliThSqzFKKk"
    "jFWp43GDiYpo+ic/1H/e/39TZo6PQ3yE8pCesp0Z0LcERalS4HHw6ZYt/KB+bkn4RjYyJ1XjprQ+b5iEfjpqQXjWKyt60Mj8cmrv"
    "clrhbmyv89YJ55/iSRVLWx75f9mq/jqIXa7StjWnilW5jbEInE2FJ7GCSUxgBqFoXOm0W8YJBl6xByTmLUG3bAslMN38/kJtLOYz"
    "OTti0vA4lI2yUEnotPOQbW85MBnNGBLWLowAVv2PFG4aEhzGtSbZPwG20/wpPjqYOx1XwVS6/+4OmYWgS6h3iQDIgLrNw4ecLIZW"
    "9TJcXuYJzfGnCzfMHE6bIzgppY7KYpplzF8Ggsu0PPqGdPfCqMhh3Ymmm+AyMQm9IR0cr4QzL7y1YHjKyg/U6JiQj4o34wdbxhUT"
    "r/LqM0xpYpAYO4fS6zD3nT8IbbhuMiXjHp4qbGxxlMv15CJ1g1sz9vPDgWdkMsWYpgzynB8DvtU6bhi1GTfEe2EGYyJUTfsgZ6Aq"
    "d3YeYyIs3fx9zdUi1dnyw3U3iVFW/CSMdTrAX2jc7zirwmpSwLsq+9b/SOa2KD+un3BSghjVZI5RsfGzZrLzwe2/exHa74YqRBZF"
    "W9ZzthjSqtc0+JHQPbbhcBJcPobv/lhyCPVFGOvCQA1MzFiRMDQ4pRPQsuYT7oktypNXBJVp0jr5KE7cCEJarE34Ji2g/txwViSA"
    "fhwD/6jXxpswPvRyHs6m5WQm5mKjizin/cHBt8pXzJrDSiuzge0vgYPIgm7v7R2V6wOgXA45JwPI7TDqhQHk8zW3sDBWViMTWBuz"
    "kfVhxCxS+Nws/bH+ghvBZ8Q9U/aKJ3CAcRRTkpUQ6EZPKMuadVvPHizMhudCWTZoPA0VroZatENueVauz5qFPBbAdP9/y2WJ91fP"
    "Mr09arBpGj3u110Et5kKlFam/Gg3ArL4JUzKENSrq1NOExnwoaCyisgvEngnsYizYxQ3M2WeS8pPBV47MPJ7VA1qkePCx9ETcsDR"
    "OelxxS9+n1sRijIvDGVuljam2ecKQl0Auf6Z8oQ0bmJqeVIODF2yuTl8+i4Bsmw/tr3tm7GJQwnXPm8ZgU3D3+T84PdkE0Ybrn/M"
    "MhZszn+XM0xIW1rVa2MRfN3OhP5Zh7+EL1SDaJ3VydaC5TXVWQ5FNmxMd32oyqmOkVMOh4YUP95mmPhkVwilMgHW5Rs5I3msXzzo"
    "WnPQyh8+CH+r642vAqEKMus6AbEXqD5mbKH9KGj0JN4R+ETZXfiuMQj+keZRb4JQ6BeBo94+b3ehIdl8jJ5o+SBddJHnooCRQ3jn"
    "/jGFqJmLONXqV77S94CKSFqf9ErBhRB3MunV3Dh3d6GPGb9Ij+8KTSEAV3l3LZ7eEh3PlGA7VaPesOwp6+p+fXmBed0wkDF1SH8o"
    "wN8Yrc/Xjft0oDd6O5aZHXU/2y/Ibp2ZmPgxwflc5++3fnI2NV+6aTjvlHL+/Yc/Ers5m/qB4b6O7AfmBg7dqOOs8dy/TjNvnQ2/"
    "wxU9/IxUfUqva3S9qdsliiLk68/8uy/8YkSkVzG485kw2T62CfXit9/+C271q9s="
))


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

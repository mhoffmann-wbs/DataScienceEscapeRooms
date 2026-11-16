# Museum Wendeburg, Monday morning. Writes the inventory files, so your code can read them
# with pd.read_csv(...). Loaded before your code runs.

with open("register.csv", "w", encoding="utf-8") as _f:
    _f.write("""\
system,inv_no,artist,title,year,acquired,width_cm,height_cm,value,note
cards,K 1,Heinrich Vogt,Mühle im Moor,1888,3.11.1903,55,46,3.060 €,Leihgabe an Bremen 2009
cards,K 2,Friedrich Hamm,Selbstbildnis,1899,7.11.1903,150,65,36.054 €,Schenkung
cards,K 3,Emile Laurent,Le Port,1894,1.12.1903,100,130,"15.950,14 €",Provenienz geprüft
cards,K 4,Greta Lindholm,Bildnis einer Dame,1901,5.12.1903,150,60 cm,17.781 €,
cards,K 5,Greta Lindholm,Möwen,1905,19.3.1907,120,54,5.269 €,restauriert 1977
cards,K 6,,,,,,,,Karte zerrissen
cards,K 7,Heinrich Vogt,Uferweg,1889,27.5.1908,150,54,52.436 €,Glas fehlt
cards,K 8,Heinrich Vogt,Selbstbildnis,1894,6.9.1910,150,100,3.091 €,
cards,K 9,Friedrich Hamm,Die Brücke,1885,,46,100,k. A.,
cards,K 10,Heinrich Vogt,Hafeneinfahrt,1872,24.10.1911,73,24 cm,8.723 €,
cards,K 11,Greta Lindholm,Abend am Deich,1897,24.10.1913,46,100,16.026 €,restauriert 1977
cards,K 12,,,,,,,,
cards,K 13,Anton Kessler,Rote Dächer,1915,10.1.1900,65,33,k. A.,
cards,K 14,Emile Laurent,Waldweg,1910,,55,38,"3.423,51 €",
cards,K 15,Paul Rösler,Nachtzug,1913,3.10.1917,100,100,39.541 €,
cards,K 16,Greta Lindholm,Kornfeld bei Worpswede,1902,Schenkung 1931,80,38 cm,"10.961,88 €",
cards,K 17,Greta Lindholm,Blaue Stunde,1892,25.6.1918,30,38,15.929 €,Schenkung
cards,K 18,Greta Lindholm,Gewitter über der Heide,1911,5.7.1919,50,100,17.966 €,Provenienz geprüft
cards,K 19,Ottilie Brückner,Stillleben mit Zitronen,1911,4.5.1920,46,24,7.400 €,
cards,K 20,Ottilie Brückner,Gelbe Vase,1920,11.5.1921,60,54,23.334 €,restauriert 1977
cards,K 21,Emile Laurent,Werft,1902,31.10.1921,120,60 cm,7.872 €,
cards,K 22,Friedrich Hamm,Ziegelei,1884,26.11.1921,-80,33,5.134 €,Rückseite beschriftet
cards,K 23,Emile Laurent,Pappeln am Fluss,1891,um 1920,30,81,31.894 €,
cards,K 24,Greta Lindholm,Gewächshaus,1895,2.5.1923,46,81 cm,6.249 €,ausgestellt 2012
cards,K 25,Ottilie Brückner,Raster II,1913,9.6.1924,30,33,k. A.,Riss unten links
cards,K 26,Heinrich Vogt,Stillleben mit Krug,1904,3.9.1924,150,130 cm,1.424 €,ausgestellt 2012
cards,K 27,Ottilie Brückner,Cafe Central,1918,21.3.1925,55,24,34.907 €,
cards,K 28,Emile Laurent,Leuchtturm,1890,9.1.1890,30,130,4.031 €,Firnis vergilbt
cards,K 29,,,,,,,,Karte leer
cards,K 30,,,,,,,,
cards,K 31,Clara Meinhardt,Dünenlandschaft,1926,28.7.1930,100,130,"3.803,21 €",
cards,K 32,Anton Kessler,Hafen bei  Nacht,1921,12.6.1931,120,130,18.500 €,Schenkung
cards,K 33,Greta Lindholm,Das Atelier,1912,28.4.1934,73,60,45.754 €,
cards,K 34,Emile Laurent,Mühle im Moor,1905,25.7.1888,65,46 cm,43.607 €,im Depot
cards,K 35,Heinrich Vogt,Der Turm,1875,20.8.1937,30,60,"7.011,74 €",
cards,K 36,,,,,,,,Karte leer
cards,K 37,Anton Kessler,Am Hafenbecken,1932,28.4.1939,55,50 cm,6.610 €,Riss unten links
cards,K 38,Paul Rösler,Fischmarkt,1928,29.9.1939,40,46 cm,k. A.,
cards,K 39,Anton Kessler,Heuernte,1932,17.4.1940,100,65,"24.228,49 €",
cards,K 40,Emile Laurent,Die  Tänzerin,1886,7.8.1940,30,24,k. A.,
cards,K 41,Greta Lindholm,Abendrot,1906,29.9.1942,92,33,2.743 €,
cards,K 42,Jakob Sander,Querschnitt,1935,14.8.1943,120,46,10.367 €,Riss unten links
cards,K 43,Heinrich Vogt,Sonntag an der Weser,1889,11.4.1950,80,24,k. A.,
cards,K 44,,,,,,,,
cards,K 45,Anton Kessler,Hafen bei Nacht,1924,27.3.1952,46,50,21.000 €,Provenienz geprüft
cards,K 46,Heinrich Vogt,Der Brief,1887,1946?,73,73,10.961 €,
cards,K 47,Ottilie Brückner,Stillleben mit Zitronen,1913,30.9.1958,120,65,6.900 €,
cards,K 48,Lotte Behrens,Kirschgarten,1931,18.5.1960,46,130 cm,k. A.,
cards,K 49,Anton Kessler,Marktplatz,1911,20.8.1961,60,81,14.099 €,
cards,K 50,Ilse Wagner,Alte Eiche,1955,13.8.1963,40,73,26.991 €,
cards,K 51,Heinrich Vogt,Bildnis einer Dame,1890,27.8.1964,55,73 cm,29.904 €,
cards,K 52,Heinrich Vogt,Komposition in Gelb,1890,4.2.1965,100,130,2.941 €,Rückseite beschriftet
cards,K 53,Anton Kessler,Nach dem Regen,1908,7.7.1966,92,65,24.783 €,
cards,K 54,Heinrich Vogt,Hinterhof,1881,25.8.1966,100,130,"6.843,08 €",
cards,K 55,Friedrich Hamm,Kartenspieler,1889,12.12.1966,55,33,2.313 €,
cards,K 56,Clara Meinhardt,Holzfäller,1956,23.7.1969,50,50,k. A.,
cards,K 57,Anton Kessler,Lichtung,1914,13.3.1972,80,60,12.576 €,Provenienz geprüft
cards,K 58,Emile Laurent,Nebel über dem Moor,1897,2.4.1972,100,46,3.080 €,
cards,K 59,,,,,,,,Karte zerrissen
cards,K 60,Emile Laurent,Bäume im Schnee,1904,16.7.1974,50,81,16.653 €,Rückseite beschriftet
cards,K 61,Clara Meinhardt,Garten im Juli,1956,11.9.1974,150,100,"2.943,61 €",
cards,K 62,,,,,,,,
cards,K 63,Heinrich Vogt,Raster I,1895,7.5.1979,100,65,13.408 €,Schenkung
cards,K 64,Greta Lindholm,Ohne Titel (Blau),1922,3.4.1980,60,60,k. A.,Firnis vergilbt
cards,K 65,Friedrich Hamm,Mädchen am Fenster,1884,6.9.1982,65,50 cm,30.449 €,
cards,K 66,Ottilie Brückner,Die Fähre,1902,10.4.1983,40,33,2.433 €,
cards,K 67,,,,,,,,Karte zerrissen
cards,K 68,Paul Rösler,Zwei Boote,1922,4.5.1985,40,-72,2.287 €,
cards,K 69,Jiri Novak,Kirschblüte,1967,1.5.1987,46,46 cm,2.242 €,
cards,K 70,Helene Duval,Wintermorgen,1985,1.10.1989,46,130,"4.322,41 €",
access,A-0451,Émile Laurent,WERFT,1902,10/31/1921,120,60,7872,ausgestellt 2012
access,A-0452,Anton Kessler,SOMMERWIESE,1918,10/25/1990,65,46,12592,
access,A-0453,Jakob Sander ,Mühle im Moor,1948,unbekannt,92,38,11265,
access,A-0454,Greta Lindholm,Feierabend,1907,6/28/1991,120,130,3501,
access,A-0455,Ilse Wagner,JUNGE MIT DRACHEN,1982,8/19/1991,92,73,2494,
access,A-0456,Anton Kessler,HAFEN BEI NACHT,1921,6/12/1931,120,130,,
access,A-0457,Zoë Hartmann,Stillleben mit Krug,1982,10/2/1992,120,33,1840,
access,A-0458,Heinrich Vogt,Heuernte,1880,12/15/1992,80,100,1764,
access,A-0459,Ilse Wagner,Querschnitt,1967,2/10/1993,50,46,"7966,57",
access,A-0460,Paul Rösler,Die Fähre,1934,7/15/1993,55,60,"2517,34",
access,A-0461,Émile Laurent ,Pappeln am Fluss  ,1891,2/25/1922,30,81,31894,
access,A-0462,Émile Laurent,CAFÉ CENTRAL,1902,9/10/1993,50,38,4313,
access,A-0463,Friedrich Hamm,MÄDCHEN AM FENSTER,1884,9/6/1982,65,50,30449,
access,A-0464,Hélène Duval,SELBSTBILDNIS,1986,9/30/1994,55,100,,Glas fehlt
access,A-0465,Émile Laurent ,Bäume im Schnee  ,1904,7/16/1974,50,81,16653,
access,A-0466,Friedrich Hamm ,Strand bei Ebbe,1904,2/1/1995,30,130,7486,
access,A-0467,Friedrich Hamm,LEUCHTTURM,1913,6/6/1995,150,130,15913,Schenkung
access,A-0468,Heinrich Vogt ,SELBSTBILDNIS,1894,9/6/1910,150,100,3091,
access,A-0469,Jakob Sander ,Garten im Juli,1941,11/6/1996,150,50,18914,neu gerahmt
access,A-0470,Hélène Duval,Regatta,1997,2/4/1888,100,46,"9925,65",
access,A-0471,Ottilie Brückner,Der Brief,1921,7/14/1997,92,33,"2088,31",Schenkung
access,A-0472,Ottilie Brückner ,Raster II  ,1913,6/9/1924,30,33,3024,
access,A-0473,Greta Lindholm,BILDNIS EINER DAME,1901,12/5/1903,150,60,17781,
access,A-0474,Émile Laurent,RASTER I,1889,9/7/1997,55,65,2110,
access,A-0475,Clara Meinhardt,Bildnis einer Dame,1932,3/7/1999,100,33,15677,neu gerahmt
access,A-0476,Friedrich Hamm,Badende,1883,8/13/1999,73,33,6472,
access,A-0477,Greta Lindholm,Alte Eiche,1925,3/6/2002,80,100,"2074,16",
access,A-0478,Ottilie Brückner,GELBE VASE,1920,5/11/1921,60,54,23334,Firnis vergilbt
access,A-0479,Hélène Duval,Spiegelung,1990,1/19/2003,50,38,1272,
access,A-0480,Tomás Ferreira,Kirschblüte,2000,2/23/2003,50,38,12770,Leihgabe an Bremen 2009
access,A-0481,Hélène Duval,Seerosen,1998,00/00/1988,30,100,12800,
access,A-0482,Émile Laurent,Schleuse,1892,1/16/2005,100,38,"1891,36",
access,A-0483,Friedrich Hamm,HAFENEINFAHRT,1901,3/1/1901,55,130,"7562,28",Rahmen beschädigt
access,A-0484,Ottilie Brückner , Stillleben mit Zitronen,1913,9/30/1958,120,65,6900,Firnis vergilbt
access,A-0485,Ottilie Brückner,Gewächshaus,1918,11/22/2005,30,81,4632,Leihgabe an Bremen 2009
access,A-0486,Jiří Novák,Komposition in Gelb,1957,2/5/2006,150,33,"4051,11",
access,A-0487,Kenji Mori,Nach dem Regen,1996,5/9/2006,65,100,14362,
access,A-0488,Hélène Duval,Der Kanal im Herbst,2002,3/22/2007,92,24,2227,im Depot
access,A-0489,Émile Laurent,Die Lesende,1909,5/31/2008,46,60,7822,
access,A-0490,Tomás Ferreira,BÄUME IM SCHNEE,1992,1/9/2009,60,50,4514,
access,A-0491,Paul Rösler,Zwei Boote,1922,5/4/1985,40,38,2287,
access,A-0492,Jakob Sander,Nachtzug,1940,10/4/2009,40,46,19475,Rahmen beschädigt
access,A-0493,Paul Rösler,GEWITTER ÜBER DER HEIDE,1911,2/6/2010,40,24,11486,
access,A-0494,Émile Laurent,Marktplatz,1880,9/30/2010,46,54,,
access,A-0495,Friedrich Hamm ,Pappeln am Fluss,1911,1/12/2011,55,130,39668,
access,A-0496,Ilse Wagner,Hinterhof,1968,3/14/2011,46,81,8363,
access,A-0497,Ilse Wagner,WALDWEG,1957,11/24/2011,100,24,,Schenkung
access,A-0498,Friedrich Hamm,OHNE TITEL (BLAU),1895,7/20/2012,60,54,5049,
access,A-0499,Anton Kessler,Bahnhof bei Regen,1929,8/4/2012,73,81,6920,Schenkung
access,A-0500,Jiří Novák,LICHTUNG,1959,10/31/2012,100,24,6002,
access,A-0501,Jiří Novák ,ROTE DÄCHER,1959,8/26/2013,73,65,3030,Riss unten links
access,A-0502,Paul Rösler,Die Schwestern,1938,9/25/2013,46,73,6577,
access,A-0503,Friedrich Hamm ,Selbstbildnis  ,1899,11/7/1903,150,65,,
access,A-0504,Heinrich Vogt,WINTERMORGEN,1905,7/25/2014,100,81,3248,neu gerahmt
access,A-0505,Paul Rösler ,Der Turm,1912,7/28/2014,60,54,"4675,03",
access,A-0506,Clara Meinhardt,Das Atelier,1957,12/4/2014,40,54,"6606,85",Schenkung
access,A-0507,Jakob Sander,Fensterblick,1932,11/16/2015,30,54,"11972,32",Rahmen beschädigt
web,W-0001,Tomás Ferreira,Badende,2015,2016-05-05,40,100,"6,273.00",Rahmen beschädigt
web,W-0002,Marta Engel,Spiegelung,2010,2016-09-27,150,38,"23,357.00",
web,W-0003,Émile Laurent,Mädchen am Fenster,1885,2016-10-15,80,50,"3,438.73",
web,W-0004,Kenji Mori,Die Schwestern,2004,2017-07-27,100,54,"5,079.00",
web,W-0005,Paul Rösler,Sonntag an der Weser,1922,2017-10-06,150,81,"50,128.00",Rückseite beschriftet
web,W-0006,Greta Lindholm,Feierabend,1907,1991-06-28,120,130,"3,501.00",Leihgabe an Bremen 2009
web,W-0007,Kenji Mori,Abendrot,1998,2018-03-03,50,130,"5,055.00",Glas fehlt
web,W-0008,Anton Kessler,Feierabend,1910,2018-08-07,55,33,"3,351.00",
web,W-0009,Hélène Duval,Seerosen,2003,2018-11-05,73,130,"15,400.00",Rahmen beschädigt
web,W-0010,Kenji Mori,Uferweg,2016,2018-11-07,100,33,"11,564.00",ausgestellt 2012
web,W-0011,Marta Engel,Ohne Titel,2017,2019-04-08,0,65,"4,200.00",
web,W-0012,Kenji Mori,Fischmarkt,1999,2019-12-19,100,50,"3,864.00",
web,W-0013,Friedrich Hamm,Fensterblick,1892,2020-01-29,60,33,"17,224.00",Provenienz geprüft
web,W-0014,Zoë Hartmann,Werft,1995,2020-02-09,92,38,"2,102.43",
web,W-0015,Émile Laurent,Die Brücke,1904,2020-08-02,73,65,"3,965.00",
web,W-0016,Greta Lindholm,Abend am Deich,1897,1913-10-24,46,100,n/a,
web,W-0017,Ottilie Brückner,Strand bei Ebbe,1906,2020-11-26,100,100,n/a,
web,W-0018,Greta Lindholm,Nebel über dem Moor,1905,2020-12-12,46,46,"1,645.44",
web,W-0019,Jiří Novák,Holzfäller,1961,2021-01-11,100,46,"1,807.57",Rückseite beschriftet
web,W-0020,Jakob Sander,Ziegelei,1969,2021-01-17,60,130,"29,130.00",Provenienz geprüft
web,W-0021,Anton Kessler,Bahnhof bei Regen,1929,2012-08-04,73,81,"6,920.00",Glas fehlt
web,W-0022,Émile Laurent,Regatta,1908,2021-08-04,60,81,"48,486.00",Firnis vergilbt
web,W-0023,Heinrich Vogt,Junge mit Drachen,1882,2021-08-04,92,50,"16,296.48",
web,W-0024,Jiří Novák,Dünenlandschaft,1951,2021-08-21,55,130,"10,264.00",
web,W-0025,Marta Engel,Ohne Titel,2019,2021-09-23,80,24,"5,600.00",im Depot
web,W-0026,Zoë Hartmann,Bahnhof bei Regen,1966,2021-10-18,73,24,"2,403.00",
web,W-0027,Friedrich Hamm,Raster II,1913,1885-05-11,150,38,"6,311.00",
web,W-0028,Paul Rösler,Fischmarkt,1928,1939-09-29,40,46,"25,483.00",
web,W-0029,Hélène Duval,Der Kanal im Herbst,2002,2007-03-22,92,24,"2,227.00",
web,W-0030,Hélène Duval,Das Atelier,1985,2022-10-17,100,60,"4,118.38",
web,W-0031,Ilse Wagner,Kartenspieler,1970,2022-10-24,46,100,"6,149.00",neu gerahmt
web,W-0032,Nora Albrecht,Der Kanal im Herbst,2012,2022-11-11,40,65,"3,663.00",
web,W-0033,Ilse Wagner,Gelbe Vase,1990,2023-09-13,65,54,"1,930.00",
web,W-0034,Marta Engel,Sommerwiese,2015,2023-10-23,120,100,"19,080.00",
web,W-0035,Jakob Sander,Der Turm,1935,2023-12-12,150,130,"39,617.00",Glas fehlt
web,W-0036,Zoë Hartmann,Kornfeld bei Worpswede,1986,2024-01-08,50,100,"2,044.00",
web,W-0037,Émile Laurent,Am Hafenbecken,1882,2024-02-17,73,130,"14,025.00",
web,W-0038,Anton Kessler,Schleuse,1926,2024-09-03,-50,65,"1,391.00",
web,W-0039,Jakob Sander,Fensterblick,1932,2015-11-16,30,54,"11,972.32",Riss unten links
web,W-0040,Friedrich Hamm,Blaue Stunde,1900,2024-12-03,73,24,"3,667.00",
web,W-0041,Marta Engel,Die Tänzerin,2011,2025-08-11,100,60,n/a,
""")

with open("schedule.csv", "w", encoding="utf-8") as _f:
    _f.write("""\
artist,title,year,sum_insured
Nora Albrecht,Der Kanal im Herbst,2012,3700
Lotte Behrens,Kirschgarten,1931,5000
Ottilie Brückner,Die Fähre,1902,2400
Ottilie Brückner,Strand bei Ebbe,1906,3300
Ottilie Brückner,Stillleben mit Zitronen,1911,7400
Ottilie Brückner,Raster II,1913,5000
Ottilie Brückner,Stillleben mit Zitronen,1913,6900
Ottilie Brückner,Café Central,1918,34900
Ottilie Brückner,Gewächshaus,1918,4600
Ottilie Brückner,Gelbe Vase,1920,23300
Ottilie Brückner,Der Brief,1921,2100
Hélène Duval,Das Atelier,1985,4100
Hélène Duval,Wintermorgen,1985,4300
Hélène Duval,Selbstbildnis,1986,25300
Hélène Duval,Spiegelung,1990,1300
Hélène Duval,Regatta,1997,9900
Hélène Duval,Seerosen,1998,12800
Hélène Duval,Der Kanal im Herbst,2002,2200
Hélène Duval,Seerosen,2003,15400
Marta Engel,Spiegelung,2010,23400
Marta Engel,Die Tänzerin,2011,2700
Marta Engel,Sommerwiese,2015,19100
Marta Engel,Ohne Titel,2017,4200
Marta Engel,Ohne Titel,2019,5600
Tomás Ferreira,Bäume im Schnee,1992,4500
Tomás Ferreira,Kirschblüte,2000,12800
Tomás Ferreira,Badende,2015,6300
Friedrich Hamm,Badende,1883,6500
Friedrich Hamm,Mädchen am Fenster,1884,30400
Friedrich Hamm,Ziegelei,1884,5100
Friedrich Hamm,Die Brücke,1885,5000
Friedrich Hamm,Kartenspieler,1889,2300
Friedrich Hamm,Fensterblick,1892,17200
Friedrich Hamm,Ohne Titel (Blau),1895,5000
Friedrich Hamm,Selbstbildnis,1899,36100
Friedrich Hamm,Blaue Stunde,1900,3700
Friedrich Hamm,Hafeneinfahrt,1901,7600
Friedrich Hamm,Strand bei Ebbe,1904,7500
Friedrich Hamm,Pappeln am Fluss,1911,39700
Friedrich Hamm,Leuchtturm,1913,15900
Friedrich Hamm,Raster II,1913,6300
Zoë Hartmann,Bahnhof bei Regen,1966,2400
Zoë Hartmann,Stillleben mit Krug,1982,1800
Zoë Hartmann,Kornfeld bei Worpswede,1986,2000
Zoë Hartmann,Werft,1995,2100
Anton Kessler,Nach dem Regen,1908,24800
Anton Kessler,Feierabend,1910,3400
Anton Kessler,Marktplatz,1911,14100
Anton Kessler,Lichtung,1914,12600
Anton Kessler,Rote Dächer,1915,5000
Anton Kessler,Sommerwiese,1918,12600
Anton Kessler,Hafen bei Nacht,1921,18500
Anton Kessler,Schleuse,1926,1400
Anton Kessler,Bahnhof bei Regen,1929,6900
Anton Kessler,Am Hafenbecken,1932,6600
Anton Kessler,Heuernte,1932,24200
Émile Laurent,Marktplatz,1880,5600
Émile Laurent,Am Hafenbecken,1882,14000
Émile Laurent,Mädchen am Fenster,1885,3400
Émile Laurent,Die Tänzerin,1886,5000
Émile Laurent,Raster I,1889,2100
Émile Laurent,Leuchtturm,1890,4000
Émile Laurent,Pappeln am Fluss,1891,31900
Émile Laurent,Schleuse,1892,1900
Émile Laurent,Le Port,1894,16000
Émile Laurent,Nebel über dem Moor,1897,3100
Émile Laurent,Café Central,1902,4300
Émile Laurent,Werft,1902,7900
Émile Laurent,Bäume im Schnee,1904,16700
Émile Laurent,Die Brücke,1904,4000
Émile Laurent,Mühle im Moor,1905,43600
Émile Laurent,Regatta,1908,48500
Émile Laurent,Die Lesende,1909,7800
Émile Laurent,Waldweg,1910,3400
Greta Lindholm,Blaue Stunde,1892,15900
Greta Lindholm,Gewächshaus,1895,6200
Greta Lindholm,Abend am Deich,1897,16000
Greta Lindholm,Bildnis einer Dame,1901,17800
Greta Lindholm,Kornfeld bei Worpswede,1902,11000
Greta Lindholm,Möwen,1905,5300
Greta Lindholm,Nebel über dem Moor,1905,1600
Greta Lindholm,Abendrot,1906,2700
Greta Lindholm,Feierabend,1907,3500
Greta Lindholm,Gewitter über der Heide,1911,18000
Greta Lindholm,Das Atelier,1912,45800
Greta Lindholm,Ohne Titel (Blau),1922,5000
Greta Lindholm,Alte Eiche,1925,2100
Clara Meinhardt,Dünenlandschaft,1926,3800
Clara Meinhardt,Bildnis einer Dame,1932,15700
Clara Meinhardt,Garten im Juli,1956,2900
Clara Meinhardt,Holzfäller,1956,5000
Clara Meinhardt,Das Atelier,1957,6600
Kenji Mori,Nach dem Regen,1996,14400
Kenji Mori,Abendrot,1998,5100
Kenji Mori,Fischmarkt,1999,3900
Kenji Mori,Die Schwestern,2004,5100
Kenji Mori,Uferweg,2016,11600
Jiří Novák,Dünenlandschaft,1951,10300
Jiří Novák,Komposition in Gelb,1957,4100
Jiří Novák,Lichtung,1959,6000
Jiří Novák,Rote Dächer,1959,3000
Jiří Novák,Holzfäller,1961,1800
Jiří Novák,Kirschblüte,1967,2200
Paul Rösler,Gewitter über der Heide,1911,11500
Paul Rösler,Der Turm,1912,4700
Paul Rösler,Nachtzug,1913,39500
Paul Rösler,Sonntag an der Weser,1922,50100
Paul Rösler,Zwei Boote,1922,2300
Paul Rösler,Fischmarkt,1928,5000
Paul Rösler,Die Fähre,1934,2500
Paul Rösler,Die Schwestern,1938,6600
Jakob Sander,Fensterblick,1932,12000
Jakob Sander,Der Turm,1935,39600
Jakob Sander,Querschnitt,1935,10400
Jakob Sander,Nachtzug,1940,19500
Jakob Sander,Garten im Juli,1941,18900
Jakob Sander,Mühle im Moor,1948,11300
Jakob Sander,Ziegelei,1969,29100
Heinrich Vogt,Hafeneinfahrt,1872,8700
Heinrich Vogt,Der Turm,1875,7000
Heinrich Vogt,Heuernte,1880,1800
Heinrich Vogt,Hinterhof,1881,6800
Heinrich Vogt,Junge mit Drachen,1882,16300
Heinrich Vogt,Der Brief,1887,11000
Heinrich Vogt,Mühle im Moor,1888,3100
Heinrich Vogt,Sonntag an der Weser,1889,5000
Heinrich Vogt,Uferweg,1889,52400
Heinrich Vogt,Bildnis einer Dame,1890,29900
Heinrich Vogt,Komposition in Gelb,1890,2900
Heinrich Vogt,Selbstbildnis,1894,3100
Heinrich Vogt,Raster I,1895,13400
Heinrich Vogt,Stillleben mit Krug,1904,1400
Heinrich Vogt,Wintermorgen,1905,3200
Ilse Wagner,Alte Eiche,1955,27000
Ilse Wagner,Waldweg,1957,6000
Ilse Wagner,Querschnitt,1967,8000
Ilse Wagner,Hinterhof,1968,8400
Ilse Wagner,Kartenspieler,1970,6100
Ilse Wagner,Junge mit Drachen,1982,2500
Ilse Wagner,Gelbe Vase,1990,1900
""")


def _ledger_norm(s):
    return (s.astype("str").str.normalize("NFKD").str.encode("ascii", "ignore").str.decode("ascii")
            .str.replace(r"\s+", " ", regex=True).str.strip().str.casefold())


def _ledger_keys(df):
    """The (artist, title, year) of each row of df, spelled the same way whatever system wrote it."""
    import pandas as pd
    if not isinstance(df, pd.DataFrame) or not {"artist", "title", "year"} <= set(df.columns):
        return None
    years = pd.to_numeric(df["year"], errors="coerce").fillna(-1).astype(int)
    return list(zip(_ledger_norm(df["artist"]), _ledger_norm(df["title"]), years))


def _ledger_reference():
    """The paintings the museum owns, and those the schedule misses."""
    import pandas as pd
    register = pd.read_csv("register.csv")
    schedule = pd.read_csv("schedule.csv")
    owned = set(_ledger_keys(register.dropna(subset=["title"])))
    return owned, owned - set(_ledger_keys(schedule))


def _ledger_paintings_ok(paintings):
    keys = _ledger_keys(paintings)
    if keys is None:
        print("`paintings` should be a table (DataFrame) with the columns `artist`, `title` and `year`.")
        print("`paintings` sollte eine Tabelle (DataFrame) mit den Spalten `artist`, `title` und `year` sein.")
        return False
    owned, _ = _ledger_reference()
    if len(keys) != len(owned) or set(keys) != owned:
        print("`paintings` doesn't have exactly one row per painting yet.")
        print("`paintings` hat noch nicht genau eine Zeile pro Gemälde.")
        return False
    return True


def _twins_check(paintings, n_paintings):
    if not _ledger_paintings_ok(paintings):
        return "not yet"
    if n_paintings is None or int(n_paintings) != len(paintings):
        print("`n_paintings` should be the number of rows of `paintings`.")
        print("`n_paintings` sollte die Zahl der Zeilen von `paintings` sein.")
        return "not yet"
    return "ok"


def _inspector_check(paintings, uninsured):
    import pandas as pd
    if not _ledger_paintings_ok(paintings):
        return "not yet"
    if isinstance(uninsured, pd.Series):
        uninsured = uninsured.to_frame().T
    if not isinstance(uninsured, pd.DataFrame):
        print("`uninsured` should be the rows (a DataFrame) of the paintings the schedule doesn't list.")
        print("`uninsured` sollte die Zeilen (ein DataFrame) der Gemälde sein, die die Liste nicht enthält.")
        return "not yet"
    _, missing = _ledger_reference()
    found = []
    for _, row in uninsured.iterrows():
        texts = set(_ledger_norm(pd.Series([v for v in row if isinstance(v, str)], dtype="str")))
        numbers = {int(v) for v in pd.to_numeric(pd.Series(list(row), dtype="object"), errors="coerce").dropna()}
        found.append(next((k for k in missing if k[0] in texts and k[1] in texts and k[2] in numbers), None))
    if len(found) != len(missing) or set(found) != missing:
        print("`uninsured` doesn't hold exactly the paintings the schedule is missing, with their artist, title and year.")
        print("`uninsured` enthält noch nicht genau die Gemälde, die der Liste fehlen, mit Künstler, Titel und Jahr.")
        return "not yet"
    return "approved"

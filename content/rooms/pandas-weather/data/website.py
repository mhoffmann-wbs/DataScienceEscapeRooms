# The archive computer: pages saved from the Alpenwetterdienst's website in October 2025. Loaded before your code runs.
# saved_pages: a dict from each page's file name (as its links name it, e.g. "index.html") to its HTML text.
saved_pages = {
    'index.html': '''<!DOCTYPE html>
<html lang="de"><head><meta charset="utf-8"><title>Stationen · Alpenwetterdienst</title></head>
<body>
<nav><a href="index.html">Stationen</a> | <a href="warnungen.html">Warnungen</a> | <a href="kontakt.html">Kontakt</a></nav>
<h1>Stationen rund um Hochfirn</h1>
<p>Entfernung in Luftlinie von der Wetterwarte Hochfirn.</p>
<ul class="stations">
  <li class="station"><a href="stationen/talboden.html">Talboden</a> <span class="km">8,2 km</span> <span class="elev">1.240 m</span></li>
  <li class="station"><a href="stationen/grauspitz.html">Grauspitz</a> <span class="km">12,5 km</span> <span class="elev">2.871 m</span></li>
  <li class="station"><a href="stationen/kreuzjoch.html">Kreuzjoch</a> <span class="km">21,7 km</span> <span class="elev">2.410 m</span></li>
  <li class="station"><a href="stationen/wetterkogel.html">Wetterkogel</a> <span class="km">27,4 km</span> <span class="elev">2.655 m</span></li>
  <li class="station"><a href="stationen/huettenalm.html">Hüttenalm</a> <span class="km">29,1 km</span> <span class="elev">1.980 m</span></li>
  <li class="station"><a href="stationen/moosbach.html">Moosbach</a> <span class="km">33,6 km</span> <span class="elev">1.460 m</span></li>
  <li class="station"><a href="stationen/hohe-scharte.html">Hohe Scharte</a> <span class="km">41,3 km</span> <span class="elev">3.012 m</span></li>
  <li class="station"><a href="stationen/felsenegg.html">Felsenegg</a> <span class="km">52,8 km</span> <span class="elev">2.230 m</span></li>
</ul>
</body></html>
''',
    'stationen/talboden.html': '''<!DOCTYPE html>
<html lang="de"><head><meta charset="utf-8"><title>Talboden · Alpenwetterdienst</title></head>
<body>
<nav><a href="index.html">Stationen</a> | <a href="warnungen.html">Warnungen</a> | <a href="kontakt.html">Kontakt</a></nav>
<h1>Station Talboden</h1>
<table class="meta">
<tr><th>Höhe</th><td>1.240 m</td></tr>
<tr><th>Betrieb seit</th><td>1947</td></tr>
</table>
<h2>Tageswerte Oktober 2025</h2>
<table class="daily">
<thead><tr><th>Tag</th><th>Tmin (°C)</th><th>Tmax (°C)</th><th>Böe (km/h)</th><th>Niederschlag (mm)</th></tr></thead>
<tbody>
<tr><td>1</td><td>-1,9</td><td>2,3</td><td>51,5</td><td>7,3</td></tr>
<tr><td>2</td><td>1,8</td><td>8,0</td><td>37,1</td><td>5,5</td></tr>
<tr><td>3</td><td>3,0</td><td>7,8</td><td>53,6</td><td>0,0</td></tr>
<tr><td>4</td><td>2,7</td><td>8,5</td><td>24,1</td><td>2,6</td></tr>
<tr><td>5</td><td>0,3</td><td>7,9</td><td>32,0</td><td>5,5</td></tr>
<tr><td>6</td><td>3,9</td><td>10,4</td><td>19,6</td><td>1,8</td></tr>
<tr><td>7</td><td>8,0</td><td>13,0</td><td>28,2</td><td>0,0</td></tr>
<tr><td>8</td><td>3,0</td><td>9,6</td><td>49,0</td><td>3,5</td></tr>
<tr><td>9</td><td>3,8</td><td>7,3</td><td>30,7</td><td>0,0</td></tr>
<tr><td>10</td><td>2,1</td><td>9,0</td><td>28,4</td><td>0,0</td></tr>
<tr><td>11</td><td>3,3</td><td>8,7</td><td>51,4</td><td>0,0</td></tr>
<tr><td>12</td><td>9,1</td><td>15,2</td><td>41,8</td><td>2,5</td></tr>
<tr><td>13</td><td>0,1</td><td>3,1</td><td>51,4</td><td>0,0</td></tr>
<tr><td>14</td><td>4,9</td><td>9,7</td><td>23,6</td><td>4,7</td></tr>
<tr><td>15</td><td>6,7</td><td>10,9</td><td>51,1</td><td>3,2</td></tr>
<tr><td>16</td><td>1,9</td><td>8,8</td><td>45,3</td><td>0,0</td></tr>
<tr><td>17</td><td>1,4</td><td>7,6</td><td>50,1</td><td>1,9</td></tr>
<tr><td>18</td><td>2,3</td><td>6,4</td><td>35,3</td><td>0,2</td></tr>
<tr><td>19</td><td>3,8</td><td>9,9</td><td>34,4</td><td>4,2</td></tr>
<tr><td>20</td><td>4,1</td><td>11,7</td><td>30,4</td><td>7,0</td></tr>
<tr><td>21</td><td>1,1</td><td>9,0</td><td>42,5</td><td>0,0</td></tr>
<tr><td>22</td><td>6,5</td><td>12,0</td><td>44,6</td><td>8,7</td></tr>
<tr><td>23</td><td>2,6</td><td>6,0</td><td>42,8</td><td>0,0</td></tr>
<tr><td>24</td><td>-0,5</td><td>7,0</td><td>43,3</td><td>6,4</td></tr>
<tr><td>25</td><td>3,8</td><td>11,6</td><td>56,0</td><td>0,0</td></tr>
<tr><td>26</td><td>-1,0</td><td>4,3</td><td>96,1</td><td>7,1</td></tr>
<tr><td>27</td><td>3,7</td><td>11,5</td><td>52,0</td><td>0,0</td></tr>
<tr><td>28</td><td>1,6</td><td>9,6</td><td>41,3</td><td>1,8</td></tr>
<tr><td>29</td><td>2,5</td><td>6,3</td><td>36,9</td><td>4,6</td></tr>
<tr><td>30</td><td>5,5</td><td>12,8</td><td>15,0</td><td>6,0</td></tr>
<tr><td>31</td><td>-0,9</td><td>6,6</td><td>43,0</td><td>2,3</td></tr>
</tbody>
</table>
<p class="note">Böe: höchste Windspitze des Tages. – = keine Messung.</p>
</body></html>
''',
    'stationen/grauspitz.html': '''<!DOCTYPE html>
<html lang="de"><head><meta charset="utf-8"><title>Grauspitz · Alpenwetterdienst</title></head>
<body>
<nav><a href="index.html">Stationen</a> | <a href="warnungen.html">Warnungen</a> | <a href="kontakt.html">Kontakt</a></nav>
<h1>Station Grauspitz</h1>
<table class="meta">
<tr><th>Höhe</th><td>2.871 m</td></tr>
<tr><th>Betrieb seit</th><td>1909</td></tr>
</table>
<h2>Tageswerte Oktober 2025</h2>
<table class="daily">
<thead><tr><th>Tag</th><th>Tmin (°C)</th><th>Tmax (°C)</th><th>Böe (km/h)</th><th>Niederschlag (mm)</th></tr></thead>
<tbody>
<tr><td>1</td><td>-1,9</td><td>5,8</td><td>68,5</td><td>0,4</td></tr>
<tr><td>2</td><td>-3,1</td><td>2,4</td><td>86,2</td><td>3,0</td></tr>
<tr><td>3</td><td>-0,7</td><td>4,4</td><td>82,1</td><td>0,0</td></tr>
<tr><td>4</td><td>-7,7</td><td>-4,4</td><td>67,2</td><td>7,5</td></tr>
<tr><td>5</td><td>0,7</td><td>8,5</td><td>59,7</td><td>5,2</td></tr>
<tr><td>6</td><td>-1,3</td><td>5,6</td><td>77,0</td><td>6,6</td></tr>
<tr><td>7</td><td>-6,2</td><td>-2,3</td><td>99,8</td><td>0,0</td></tr>
<tr><td>8</td><td>-0,4</td><td>5,7</td><td>78,3</td><td>3,0</td></tr>
<tr><td>9</td><td>0,6</td><td>7,8</td><td>69,0</td><td>0,0</td></tr>
<tr><td>10</td><td>-4,5</td><td>-0,5</td><td>–</td><td>5,1</td></tr>
<tr><td>11</td><td>0,8</td><td>6,2</td><td>73,3</td><td>0,0</td></tr>
<tr><td>12</td><td>-0,4</td><td>4,0</td><td>62,3</td><td>3,3</td></tr>
<tr><td>13</td><td>-0,7</td><td>5,2</td><td>80,4</td><td>0,0</td></tr>
<tr><td>14</td><td>-3,0</td><td>1,1</td><td>80,2</td><td>0,7</td></tr>
<tr><td>15</td><td>0,2</td><td>3,3</td><td>59,9</td><td>1,7</td></tr>
<tr><td>16</td><td>-5,9</td><td>-1,5</td><td>59,6</td><td>2,0</td></tr>
<tr><td>17</td><td>-0,6</td><td>4,8</td><td>88,8</td><td>0,0</td></tr>
<tr><td>18</td><td>-2,2</td><td>4,9</td><td>103,4</td><td>6,4</td></tr>
<tr><td>19</td><td>-3,8</td><td>1,6</td><td>98,9</td><td>1,3</td></tr>
<tr><td>20</td><td>-2,6</td><td>4,1</td><td>76,0</td><td>6,5</td></tr>
<tr><td>21</td><td>-0,1</td><td>3,7</td><td>68,3</td><td>4,5</td></tr>
<tr><td>22</td><td>-1,0</td><td>5,8</td><td>40,0</td><td>1,8</td></tr>
<tr><td>23</td><td>-3,9</td><td>1,0</td><td>43,6</td><td>0,0</td></tr>
<tr><td>24</td><td>-2,0</td><td>6,0</td><td>68,6</td><td>7,1</td></tr>
<tr><td>25</td><td>-2,3</td><td>1,1</td><td>98,0</td><td>0,0</td></tr>
<tr><td>26</td><td>-2,6</td><td>2,5</td><td>171,4</td><td>5,9</td></tr>
<tr><td>27</td><td>-1,1</td><td>6,9</td><td>91,0</td><td>0,3</td></tr>
<tr><td>28</td><td>-4,4</td><td>2,4</td><td>56,4</td><td>5,5</td></tr>
<tr><td>29</td><td>-0,4</td><td>6,4</td><td>71,7</td><td>1,5</td></tr>
<tr><td>30</td><td>-0,6</td><td>3,7</td><td>64,5</td><td>0,0</td></tr>
<tr><td>31</td><td>-0,8</td><td>3,3</td><td>75,1</td><td>0,5</td></tr>
</tbody>
</table>
<p class="note">Böe: höchste Windspitze des Tages. – = keine Messung.</p>
</body></html>
''',
    'stationen/kreuzjoch.html': '''<!DOCTYPE html>
<html lang="de"><head><meta charset="utf-8"><title>Kreuzjoch · Alpenwetterdienst</title></head>
<body>
<nav><a href="index.html">Stationen</a> | <a href="warnungen.html">Warnungen</a> | <a href="kontakt.html">Kontakt</a></nav>
<h1>Station Kreuzjoch</h1>
<table class="meta">
<tr><th>Höhe</th><td>2.410 m</td></tr>
<tr><th>Betrieb seit</th><td>1927</td></tr>
</table>
<h2>Tageswerte Oktober 2025</h2>
<table class="daily">
<thead><tr><th>Tag</th><th>Tmin (°C)</th><th>Tmax (°C)</th><th>Böe (km/h)</th><th>Niederschlag (mm)</th></tr></thead>
<tbody>
<tr><td>1</td><td>-3,3</td><td>3,6</td><td>71,9</td><td>0,0</td></tr>
<tr><td>2</td><td>0,1</td><td>5,1</td><td>80,5</td><td>5,6</td></tr>
<tr><td>3</td><td>-1,5</td><td>4,6</td><td>62,1</td><td>0,0</td></tr>
<tr><td>4</td><td>2,4</td><td>10,1</td><td>58,9</td><td>0,0</td></tr>
<tr><td>5</td><td>0,6</td><td>4,9</td><td>75,8</td><td>0,0</td></tr>
<tr><td>6</td><td>0,5</td><td>7,9</td><td>79,3</td><td>2,5</td></tr>
<tr><td>7</td><td>0,5</td><td>3,8</td><td>41,9</td><td>1,4</td></tr>
<tr><td>8</td><td>1,3</td><td>7,4</td><td>77,2</td><td>3,6</td></tr>
<tr><td>9</td><td>5,7</td><td>12,3</td><td>53,0</td><td>4,4</td></tr>
<tr><td>10</td><td>0,2</td><td>4,2</td><td>71,7</td><td>7,0</td></tr>
<tr><td>11</td><td>3,1</td><td>8,3</td><td>49,4</td><td>0,0</td></tr>
<tr><td>12</td><td>0,4</td><td>5,9</td><td>70,1</td><td>1,7</td></tr>
<tr><td>13</td><td>-0,0</td><td>5,0</td><td>67,9</td><td>2,1</td></tr>
<tr><td>14</td><td>-3,1</td><td>2,7</td><td>88,1</td><td>4,8</td></tr>
<tr><td>15</td><td>-4,0</td><td>1,7</td><td>75,5</td><td>0,0</td></tr>
<tr><td>16</td><td>3,2</td><td>9,1</td><td>64,1</td><td>5,8</td></tr>
<tr><td>17</td><td>1,7</td><td>7,0</td><td>58,6</td><td>1,8</td></tr>
<tr><td>18</td><td>-2,0</td><td>2,5</td><td>38,1</td><td>1,4</td></tr>
<tr><td>19</td><td>1,1</td><td>7,5</td><td>55,5</td><td>7,4</td></tr>
<tr><td>20</td><td>0,4</td><td>5,7</td><td>68,4</td><td>0,6</td></tr>
<tr><td>21</td><td>0,8</td><td>8,3</td><td>89,2</td><td>0,0</td></tr>
<tr><td>22</td><td>-1,1</td><td>3,2</td><td>71,5</td><td>0,6</td></tr>
<tr><td>23</td><td>-3,6</td><td>2,3</td><td>79,0</td><td>0,0</td></tr>
<tr><td>24</td><td>3,6</td><td>7,8</td><td>72,7</td><td>2,4</td></tr>
<tr><td>25</td><td>-1,6</td><td>4,0</td><td>86,8</td><td>0,3</td></tr>
<tr><td>26</td><td>-5,0</td><td>-1,3</td><td>152,9</td><td>0,3</td></tr>
<tr><td>27</td><td>-0,5</td><td>2,5</td><td>80,6</td><td>6,0</td></tr>
<tr><td>28</td><td>1,5</td><td>7,2</td><td>55,6</td><td>5,0</td></tr>
<tr><td>29</td><td>3,2</td><td>6,7</td><td>78,0</td><td>0,1</td></tr>
<tr><td>30</td><td>-2,1</td><td>2,4</td><td>70,3</td><td>0,5</td></tr>
<tr><td>31</td><td>1,1</td><td>8,9</td><td>61,5</td><td>4,7</td></tr>
</tbody>
</table>
<p class="note">Böe: höchste Windspitze des Tages. – = keine Messung.</p>
</body></html>
''',
    'stationen/wetterkogel.html': '''<!DOCTYPE html>
<html lang="de"><head><meta charset="utf-8"><title>Wetterkogel · Alpenwetterdienst</title></head>
<body>
<nav><a href="index.html">Stationen</a> | <a href="warnungen.html">Warnungen</a> | <a href="kontakt.html">Kontakt</a></nav>
<h1>Station Wetterkogel</h1>
<table class="meta">
<tr><th>Höhe</th><td>2.655 m</td></tr>
<tr><th>Betrieb seit</th><td>1908</td></tr>
</table>
<h2>Tageswerte Oktober 2025</h2>
<table class="daily">
<thead><tr><th>Tag</th><th>Tmin (°C)</th><th>Tmax (°C)</th><th>Böe (km/h)</th><th>Niederschlag (mm)</th></tr></thead>
<tbody>
<tr><td>1</td><td>-3,1</td><td>4,0</td><td>60,5</td><td>0,0</td></tr>
<tr><td>2</td><td>2,4</td><td>6,6</td><td>69,1</td><td>2,0</td></tr>
<tr><td>3</td><td>-1,6</td><td>5,4</td><td>75,0</td><td>0,0</td></tr>
<tr><td>4</td><td>-1,8</td><td>2,0</td><td>54,3</td><td>0,0</td></tr>
<tr><td>5</td><td>-3,5</td><td>1,6</td><td>82,1</td><td>0,0</td></tr>
<tr><td>6</td><td>1,4</td><td>5,6</td><td>59,5</td><td>6,7</td></tr>
<tr><td>7</td><td>-0,9</td><td>2,4</td><td>64,5</td><td>5,5</td></tr>
<tr><td>8</td><td>-1,9</td><td>2,9</td><td>87,2</td><td>3,1</td></tr>
<tr><td>9</td><td>-1,1</td><td>4,8</td><td>68,9</td><td>1,6</td></tr>
<tr><td>10</td><td>1,9</td><td>5,0</td><td>65,9</td><td>5,0</td></tr>
<tr><td>11</td><td>-4,2</td><td>0,1</td><td>60,2</td><td>0,0</td></tr>
<tr><td>12</td><td>-0,5</td><td>4,6</td><td>61,8</td><td>1,8</td></tr>
<tr><td>13</td><td>0,1</td><td>4,7</td><td>79,9</td><td>7,0</td></tr>
<tr><td>14</td><td>-2,1</td><td>5,0</td><td>56,9</td><td>0,6</td></tr>
<tr><td>15</td><td>2,7</td><td>9,9</td><td>74,3</td><td>0,0</td></tr>
<tr><td>16</td><td>-2,3</td><td>3,4</td><td>64,8</td><td>4,2</td></tr>
<tr><td>17</td><td>4,1</td><td>10,3</td><td>66,3</td><td>5,5</td></tr>
<tr><td>18</td><td>1,8</td><td>5,6</td><td>93,6</td><td>3,6</td></tr>
<tr><td>19</td><td>-1,8</td><td>2,3</td><td>63,4</td><td>0,2</td></tr>
<tr><td>20</td><td>1,2</td><td>6,9</td><td>48,9</td><td>5,2</td></tr>
<tr><td>21</td><td>3,0</td><td>10,3</td><td>62,5</td><td>0,0</td></tr>
<tr><td>22</td><td>1,4</td><td>5,6</td><td>38,0</td><td>0,0</td></tr>
<tr><td>23</td><td>-2,9</td><td>3,7</td><td>42,0</td><td>9,2</td></tr>
<tr><td>24</td><td>-0,1</td><td>5,5</td><td>71,5</td><td>0,0</td></tr>
<tr><td>25</td><td>-0,6</td><td>3,8</td><td>92,4</td><td>1,9</td></tr>
<tr><td>26</td><td>-0,9</td><td>6,3</td><td>–</td><td>3,2</td></tr>
<tr><td>27</td><td>-1,4</td><td>5,8</td><td>85,8</td><td>4,3</td></tr>
<tr><td>28</td><td>0,4</td><td>7,8</td><td>84,7</td><td>4,0</td></tr>
<tr><td>29</td><td>1,7</td><td>7,7</td><td>85,5</td><td>0,4</td></tr>
<tr><td>30</td><td>-3,5</td><td>3,5</td><td>74,8</td><td>6,0</td></tr>
<tr><td>31</td><td>0,0</td><td>7,9</td><td>56,8</td><td>0,6</td></tr>
</tbody>
</table>
<p class="note">Böe: höchste Windspitze des Tages. – = keine Messung.</p>
</body></html>
''',
    'stationen/huettenalm.html': '''<!DOCTYPE html>
<html lang="de"><head><meta charset="utf-8"><title>Hüttenalm · Alpenwetterdienst</title></head>
<body>
<nav><a href="index.html">Stationen</a> | <a href="warnungen.html">Warnungen</a> | <a href="kontakt.html">Kontakt</a></nav>
<h1>Station Hüttenalm</h1>
<table class="meta">
<tr><th>Höhe</th><td>1.980 m</td></tr>
<tr><th>Betrieb seit</th><td>1976</td></tr>
</table>
<h2>Tageswerte Oktober 2025</h2>
<table class="daily">
<thead><tr><th>Tag</th><th>Tmin (°C)</th><th>Tmax (°C)</th><th>Böe (km/h)</th><th>Niederschlag (mm)</th></tr></thead>
<tbody>
<tr><td>1</td><td>3,6</td><td>8,7</td><td>42,5</td><td>0,0</td></tr>
<tr><td>2</td><td>-4,1</td><td>0,7</td><td>62,6</td><td>0,4</td></tr>
<tr><td>3</td><td>-3,9</td><td>2,2</td><td>62,4</td><td>0,0</td></tr>
<tr><td>4</td><td>1,0</td><td>4,4</td><td>–</td><td>0,0</td></tr>
<tr><td>5</td><td>-0,5</td><td>6,7</td><td>51,7</td><td>10,7</td></tr>
<tr><td>6</td><td>-0,8</td><td>4,4</td><td>63,1</td><td>0,0</td></tr>
<tr><td>7</td><td>1,2</td><td>5,9</td><td>65,9</td><td>0,0</td></tr>
<tr><td>8</td><td>5,7</td><td>13,1</td><td>48,2</td><td>3,0</td></tr>
<tr><td>9</td><td>1,3</td><td>5,0</td><td>54,8</td><td>0,0</td></tr>
<tr><td>10</td><td>2,1</td><td>5,1</td><td>66,1</td><td>0,0</td></tr>
<tr><td>11</td><td>-3,7</td><td>-0,3</td><td>35,1</td><td>7,1</td></tr>
<tr><td>12</td><td>0,9</td><td>4,6</td><td>23,5</td><td>0,0</td></tr>
<tr><td>13</td><td>3,5</td><td>9,7</td><td>59,1</td><td>0,0</td></tr>
<tr><td>14</td><td>-8,0</td><td>-3,5</td><td>33,8</td><td>0,0</td></tr>
<tr><td>15</td><td>-1,0</td><td>2,8</td><td>48,1</td><td>1,5</td></tr>
<tr><td>16</td><td>7,6</td><td>12,6</td><td>41,0</td><td>2,4</td></tr>
<tr><td>17</td><td>5,7</td><td>10,8</td><td>55,8</td><td>3,6</td></tr>
<tr><td>18</td><td>0,3</td><td>5,8</td><td>66,7</td><td>0,0</td></tr>
<tr><td>19</td><td>-2,1</td><td>4,0</td><td>54,6</td><td>2,3</td></tr>
<tr><td>20</td><td>3,9</td><td>10,2</td><td>58,0</td><td>3,6</td></tr>
<tr><td>21</td><td>0,8</td><td>5,1</td><td>36,7</td><td>0,0</td></tr>
<tr><td>22</td><td>4,2</td><td>9,0</td><td>31,5</td><td>0,4</td></tr>
<tr><td>23</td><td>0,7</td><td>8,3</td><td>33,7</td><td>0,0</td></tr>
<tr><td>24</td><td>5,0</td><td>9,2</td><td>74,8</td><td>4,9</td></tr>
<tr><td>25</td><td>-1,3</td><td>5,0</td><td>72,8</td><td>1,6</td></tr>
<tr><td>26</td><td>4,8</td><td>11,2</td><td>143,8</td><td>4,7</td></tr>
<tr><td>27</td><td>-0,3</td><td>3,9</td><td>–</td><td>2,9</td></tr>
<tr><td>28</td><td>-2,1</td><td>1,9</td><td>64,9</td><td>7,3</td></tr>
<tr><td>29</td><td>-0,2</td><td>5,3</td><td>57,8</td><td>4,4</td></tr>
<tr><td>30</td><td>2,2</td><td>5,9</td><td>57,2</td><td>0,0</td></tr>
<tr><td>31</td><td>-1,9</td><td>2,2</td><td>38,6</td><td>1,2</td></tr>
</tbody>
</table>
<p class="note">Böe: höchste Windspitze des Tages. – = keine Messung.</p>
</body></html>
''',
    'stationen/moosbach.html': '''<!DOCTYPE html>
<html lang="de"><head><meta charset="utf-8"><title>Moosbach · Alpenwetterdienst</title></head>
<body>
<nav><a href="index.html">Stationen</a> | <a href="warnungen.html">Warnungen</a> | <a href="kontakt.html">Kontakt</a></nav>
<h1>Station Moosbach</h1>
<table class="meta">
<tr><th>Höhe</th><td>1.460 m</td></tr>
<tr><th>Betrieb seit</th><td>1940</td></tr>
</table>
<h2>Tageswerte Oktober 2025</h2>
<table class="daily">
<thead><tr><th>Tag</th><th>Tmin (°C)</th><th>Tmax (°C)</th><th>Böe (km/h)</th><th>Niederschlag (mm)</th></tr></thead>
<tbody>
<tr><td>1</td><td>0,2</td><td>5,1</td><td>57,5</td><td>0,0</td></tr>
<tr><td>2</td><td>3,5</td><td>11,2</td><td>21,1</td><td>2,1</td></tr>
<tr><td>3</td><td>1,7</td><td>8,7</td><td>58,0</td><td>1,5</td></tr>
<tr><td>4</td><td>-0,0</td><td>5,9</td><td>44,5</td><td>1,4</td></tr>
<tr><td>5</td><td>2,6</td><td>6,1</td><td>39,4</td><td>0,0</td></tr>
<tr><td>6</td><td>-0,5</td><td>6,6</td><td>45,5</td><td>0,0</td></tr>
<tr><td>7</td><td>2,4</td><td>9,7</td><td>53,4</td><td>0,0</td></tr>
<tr><td>8</td><td>5,8</td><td>13,2</td><td>37,4</td><td>8,8</td></tr>
<tr><td>9</td><td>1,8</td><td>8,5</td><td>–</td><td>6,9</td></tr>
<tr><td>10</td><td>2,6</td><td>7,8</td><td>49,9</td><td>2,3</td></tr>
<tr><td>11</td><td>2,7</td><td>5,8</td><td>41,2</td><td>5,4</td></tr>
<tr><td>12</td><td>1,1</td><td>7,9</td><td>49,8</td><td>5,1</td></tr>
<tr><td>13</td><td>3,7</td><td>7,2</td><td>49,4</td><td>7,8</td></tr>
<tr><td>14</td><td>0,8</td><td>4,9</td><td>40,4</td><td>0,0</td></tr>
<tr><td>15</td><td>0,9</td><td>8,5</td><td>60,2</td><td>4,9</td></tr>
<tr><td>16</td><td>3,4</td><td>7,0</td><td>42,1</td><td>2,1</td></tr>
<tr><td>17</td><td>3,6</td><td>8,9</td><td>43,7</td><td>0,0</td></tr>
<tr><td>18</td><td>2,6</td><td>8,3</td><td>29,1</td><td>0,0</td></tr>
<tr><td>19</td><td>-0,2</td><td>7,7</td><td>50,9</td><td>0,1</td></tr>
<tr><td>20</td><td>2,2</td><td>6,9</td><td>31,3</td><td>3,6</td></tr>
<tr><td>21</td><td>2,3</td><td>5,5</td><td>54,6</td><td>2,2</td></tr>
<tr><td>22</td><td>3,3</td><td>11,2</td><td>50,2</td><td>6,0</td></tr>
<tr><td>23</td><td>3,4</td><td>8,4</td><td>31,5</td><td>1,8</td></tr>
<tr><td>24</td><td>1,5</td><td>4,7</td><td>46,4</td><td>3,4</td></tr>
<tr><td>25</td><td>5,0</td><td>13,0</td><td>63,0</td><td>3,0</td></tr>
<tr><td>26</td><td>2,5</td><td>8,1</td><td>151,2</td><td>6,0</td></tr>
<tr><td>27</td><td>5,1</td><td>9,8</td><td>58,5</td><td>0,1</td></tr>
<tr><td>28</td><td>3,8</td><td>9,4</td><td>41,4</td><td>6,4</td></tr>
<tr><td>29</td><td>2,6</td><td>5,9</td><td>27,2</td><td>0,0</td></tr>
<tr><td>30</td><td>-2,2</td><td>5,3</td><td>58,0</td><td>8,7</td></tr>
<tr><td>31</td><td>4,6</td><td>9,2</td><td>33,8</td><td>10,7</td></tr>
</tbody>
</table>
<p class="note">Böe: höchste Windspitze des Tages. – = keine Messung.</p>
</body></html>
''',
    'stationen/hohe-scharte.html': '''<!DOCTYPE html>
<html lang="de"><head><meta charset="utf-8"><title>Hohe Scharte · Alpenwetterdienst</title></head>
<body>
<nav><a href="index.html">Stationen</a> | <a href="warnungen.html">Warnungen</a> | <a href="kontakt.html">Kontakt</a></nav>
<h1>Station Hohe Scharte</h1>
<table class="meta">
<tr><th>Höhe</th><td>3.012 m</td></tr>
<tr><th>Betrieb seit</th><td>1916</td></tr>
</table>
<h2>Tageswerte Oktober 2025</h2>
<table class="daily">
<thead><tr><th>Tag</th><th>Tmin (°C)</th><th>Tmax (°C)</th><th>Böe (km/h)</th><th>Niederschlag (mm)</th></tr></thead>
<tbody>
<tr><td>1</td><td>-5,9</td><td>-0,1</td><td>80,9</td><td>0,0</td></tr>
<tr><td>2</td><td>-3,1</td><td>1,1</td><td>–</td><td>3,5</td></tr>
<tr><td>3</td><td>-3,7</td><td>2,1</td><td>57,1</td><td>0,0</td></tr>
<tr><td>4</td><td>-2,1</td><td>3,8</td><td>84,4</td><td>6,6</td></tr>
<tr><td>5</td><td>-0,3</td><td>5,6</td><td>81,4</td><td>0,0</td></tr>
<tr><td>6</td><td>-3,3</td><td>3,4</td><td>78,0</td><td>2,6</td></tr>
<tr><td>7</td><td>-0,6</td><td>2,9</td><td>77,5</td><td>0,0</td></tr>
<tr><td>8</td><td>-3,6</td><td>1,8</td><td>79,1</td><td>6,1</td></tr>
<tr><td>9</td><td>-3,3</td><td>2,0</td><td>106,9</td><td>4,0</td></tr>
<tr><td>10</td><td>-1,0</td><td>3,5</td><td>72,5</td><td>5,7</td></tr>
<tr><td>11</td><td>-5,5</td><td>-0,9</td><td>73,7</td><td>1,1</td></tr>
<tr><td>12</td><td>1,5</td><td>9,1</td><td>102,9</td><td>0,0</td></tr>
<tr><td>13</td><td>0,2</td><td>8,0</td><td>110,3</td><td>1,6</td></tr>
<tr><td>14</td><td>1,0</td><td>7,8</td><td>–</td><td>3,6</td></tr>
<tr><td>15</td><td>-2,6</td><td>3,5</td><td>79,6</td><td>0,2</td></tr>
<tr><td>16</td><td>-4,0</td><td>3,7</td><td>58,7</td><td>0,0</td></tr>
<tr><td>17</td><td>-1,9</td><td>2,7</td><td>50,5</td><td>5,9</td></tr>
<tr><td>18</td><td>-4,9</td><td>3,0</td><td>62,6</td><td>0,0</td></tr>
<tr><td>19</td><td>-4,5</td><td>0,5</td><td>67,8</td><td>0,0</td></tr>
<tr><td>20</td><td>0,3</td><td>7,5</td><td>73,0</td><td>5,4</td></tr>
<tr><td>21</td><td>1,9</td><td>8,9</td><td>102,6</td><td>4,2</td></tr>
<tr><td>22</td><td>-1,0</td><td>3,1</td><td>39,1</td><td>6,9</td></tr>
<tr><td>23</td><td>-7,4</td><td>-2,0</td><td>90,4</td><td>0,9</td></tr>
<tr><td>24</td><td>-3,6</td><td>2,0</td><td>102,8</td><td>0,9</td></tr>
<tr><td>25</td><td>-0,4</td><td>5,8</td><td>105,0</td><td>4,5</td></tr>
<tr><td>26</td><td>-4,2</td><td>3,6</td><td>188,2</td><td>2,8</td></tr>
<tr><td>27</td><td>-0,2</td><td>6,2</td><td>97,5</td><td>0,0</td></tr>
<tr><td>28</td><td>-0,1</td><td>5,8</td><td>72,5</td><td>4,2</td></tr>
<tr><td>29</td><td>-4,1</td><td>2,1</td><td>56,5</td><td>3,6</td></tr>
<tr><td>30</td><td>-2,1</td><td>3,0</td><td>67,3</td><td>0,0</td></tr>
<tr><td>31</td><td>-4,2</td><td>0,6</td><td>75,2</td><td>6,6</td></tr>
</tbody>
</table>
<p class="note">Böe: höchste Windspitze des Tages. – = keine Messung.</p>
</body></html>
''',
    'stationen/felsenegg.html': '''<!DOCTYPE html>
<html lang="de"><head><meta charset="utf-8"><title>Felsenegg · Alpenwetterdienst</title></head>
<body>
<nav><a href="index.html">Stationen</a> | <a href="warnungen.html">Warnungen</a> | <a href="kontakt.html">Kontakt</a></nav>
<h1>Station Felsenegg</h1>
<table class="meta">
<tr><th>Höhe</th><td>2.230 m</td></tr>
<tr><th>Betrieb seit</th><td>1929</td></tr>
</table>
<h2>Tageswerte Oktober 2025</h2>
<table class="daily">
<thead><tr><th>Tag</th><th>Tmin (°C)</th><th>Tmax (°C)</th><th>Böe (km/h)</th><th>Niederschlag (mm)</th></tr></thead>
<tbody>
<tr><td>1</td><td>-1,6</td><td>4,0</td><td>37,3</td><td>7,9</td></tr>
<tr><td>2</td><td>-2,1</td><td>4,0</td><td>28,5</td><td>6,2</td></tr>
<tr><td>3</td><td>3,1</td><td>9,9</td><td>80,5</td><td>6,1</td></tr>
<tr><td>4</td><td>0,0</td><td>5,5</td><td>48,8</td><td>3,9</td></tr>
<tr><td>5</td><td>0,9</td><td>6,3</td><td>53,0</td><td>4,2</td></tr>
<tr><td>6</td><td>2,7</td><td>6,3</td><td>53,6</td><td>2,3</td></tr>
<tr><td>7</td><td>1,9</td><td>5,7</td><td>48,5</td><td>0,0</td></tr>
<tr><td>8</td><td>1,7</td><td>7,5</td><td>89,7</td><td>2,9</td></tr>
<tr><td>9</td><td>0,0</td><td>7,2</td><td>43,9</td><td>3,3</td></tr>
<tr><td>10</td><td>-1,6</td><td>3,1</td><td>63,3</td><td>6,6</td></tr>
<tr><td>11</td><td>-0,0</td><td>5,0</td><td>48,4</td><td>7,7</td></tr>
<tr><td>12</td><td>3,0</td><td>6,3</td><td>63,6</td><td>5,2</td></tr>
<tr><td>13</td><td>-4,0</td><td>3,9</td><td>55,7</td><td>0,4</td></tr>
<tr><td>14</td><td>3,5</td><td>8,3</td><td>32,1</td><td>3,2</td></tr>
<tr><td>15</td><td>1,6</td><td>7,1</td><td>40,1</td><td>9,5</td></tr>
<tr><td>16</td><td>-2,0</td><td>6,0</td><td>–</td><td>13,8</td></tr>
<tr><td>17</td><td>-4,3</td><td>0,9</td><td>51,2</td><td>0,0</td></tr>
<tr><td>18</td><td>5,4</td><td>8,9</td><td>58,6</td><td>0,0</td></tr>
<tr><td>19</td><td>0,4</td><td>4,5</td><td>61,0</td><td>4,3</td></tr>
<tr><td>20</td><td>-0,4</td><td>6,4</td><td>39,8</td><td>1,4</td></tr>
<tr><td>21</td><td>-1,5</td><td>4,2</td><td>49,5</td><td>5,0</td></tr>
<tr><td>22</td><td>3,1</td><td>10,0</td><td>75,6</td><td>5,2</td></tr>
<tr><td>23</td><td>2,9</td><td>7,9</td><td>66,3</td><td>0,0</td></tr>
<tr><td>24</td><td>2,4</td><td>8,0</td><td>40,4</td><td>7,3</td></tr>
<tr><td>25</td><td>3,4</td><td>8,8</td><td>77,0</td><td>0,0</td></tr>
<tr><td>26</td><td>-0,5</td><td>3,4</td><td>119,5</td><td>15,9</td></tr>
<tr><td>27</td><td>0,4</td><td>7,1</td><td>71,5</td><td>5,4</td></tr>
<tr><td>28</td><td>3,9</td><td>8,8</td><td>42,8</td><td>8,2</td></tr>
<tr><td>29</td><td>0,2</td><td>4,0</td><td>58,7</td><td>0,0</td></tr>
<tr><td>30</td><td>-3,6</td><td>2,8</td><td>36,4</td><td>0,0</td></tr>
<tr><td>31</td><td>0,9</td><td>7,3</td><td>46,2</td><td>5,7</td></tr>
</tbody>
</table>
<p class="note">Böe: höchste Windspitze des Tages. – = keine Messung.</p>
</body></html>
''',
}


def _is_num(v):
    from numbers import Real
    return isinstance(v, Real) and not isinstance(v, bool) and v == v


def _verdict(problems):
    for p in problems:
        print(p)
    return "approved" if not problems else "rejected"


def _utc(v):
    """A single time as a UTC Timestamp (naive times count as UTC), or None."""
    import pandas as _pd
    try:
        t = _pd.Timestamp(v)
    except Exception:
        return None
    if t is _pd.NaT or t != t:
        return None
    return t.tz_localize("UTC") if t.tzinfo is None else t.tz_convert("UTC")


_NEAR = {'Talboden': 96.1, 'Grauspitz': 171.4, 'Kreuzjoch': 152.9, 'Wetterkogel': None, 'Hüttenalm': 143.8}


def _website_check(gusts, confirming):
    """The website: the 26 October gust of every station within the committee's distance, and how many confirm."""
    problems = []
    try:
        got = {str(k).strip(): v for k, v in dict(gusts).items()}
    except Exception:
        got = None
    if got is None:
        problems.append("gusts should map each station's name to its gust on 26 October (a dict or a Series). / gusts soll jedem Stationsnamen seine Böe am 26. Oktober zuordnen (ein dict oder eine Series).")
    else:
        extra = set(got) - set(_NEAR)
        missing = set(_NEAR) - set(got)
        if extra and not missing:
            problems.append("gusts has stations that are too far away. / gusts enthält Stationen, die zu weit weg sind.")
        elif missing:
            problems.append("gusts is missing stations that are close enough. / In gusts fehlen Stationen, die nah genug sind.")
        else:
            for k, ref in _NEAR.items():
                v = got[k]
                none = v is None or (isinstance(v, float) and v != v) or (hasattr(v, "__float__") and not isinstance(v, str) and float(v) != float(v))
                if ref is None:
                    if not none:
                        problems.append(f"gusts: {k} has no gust on 26 October (–), so its value should be NaN. / gusts: {k} hat keine Böe am 26. Oktober (–), sein Wert soll also NaN sein.")
                    continue
                try:
                    fv = float(v)
                except Exception:
                    problems.append(f"gusts: the value for {k} should be a number. / gusts: der Wert für {k} soll eine Zahl sein.")
                    continue
                if abs(fv - ref * 10) < 0.01:
                    problems.append(f"gusts: {k} reads {fv:g} km/h. How does this website write decimals? / gusts: {k} hat {fv:g} km/h. Wie schreibt diese Website Dezimalzahlen?")
                elif abs(fv - ref) > 0.01:
                    problems.append(f"gusts: the value for {k} is off: its highest gust on 26 October. / gusts: der Wert für {k} stimmt nicht: seine höchste Böe am 26. Oktober.")
    if not _is_num(confirming) or int(confirming) != 3:
        problems.append("confirming is off: how many of these stations confirm the storm, by the committee's rule? / confirming stimmt nicht: Wie viele dieser Stationen bestätigen den Sturm, nach der Regel der Kommission?")
    return _verdict(problems)

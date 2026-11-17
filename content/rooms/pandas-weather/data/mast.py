# The mast computer: the station's weather API, as the archive keeps it. Loaded before your code runs.
# api_get(cursor) returns one page of 10-minute records from the anemometer on the north mast, already parsed
# from JSON (a dict); the page's "next" holds the cursor for the page after it, or None on the last page.
import copy as _copy
import json as _json

_PAGES = _json.loads((
    '{"":{"station":"HFN","count":25,"data":[{"time":"2025-10-25T12:00:00Z","temperature":{"value":-1.8,"'
    'unit":"°C"},"wind":{"speed":32,"gust":49,"direction":300,"unit":"km/h"}},{"time":"2025-10-25T12:10:0'
    '0Z","temperature":{"value":-1.3,"unit":"°C"},"wind":{"speed":43,"gust":62,"direction":290,"unit":"km'
    '/h"}},{"time":"2025-10-25T12:20:00Z","temperature":{"value":-1.7,"unit":"°C"},"wind":{"speed":41,"gu'
    'st":59,"direction":270,"unit":"km/h"}},{"time":"2025-10-25T12:30:00Z","temperature":{"value":-1.5,"u'
    'nit":"°C"},"wind":{"speed":33,"gust":55,"direction":290,"unit":"km/h"}},{"time":"2025-10-25T12:40:00'
    'Z","temperature":{"value":-1.9,"unit":"°C"},"wind":{"speed":31,"gust":47,"direction":290,"unit":"km/'
    'h"}},{"time":"2025-10-25T12:50:00Z","temperature":{"value":-1.6,"unit":"°C"},"wind":{"speed":45,"gus'
    't":67,"direction":285,"unit":"km/h"}},{"time":"2025-10-25T13:00:00Z","temperature":{"value":-1.4,"un'
    'it":"°C"},"wind":{"speed":37,"gust":57,"direction":275,"unit":"km/h"}},{"time":"2025-10-25T13:10:00Z'
    '","temperature":{"value":-1.9,"unit":"°C"},"wind":{"speed":42,"gust":64,"direction":270,"unit":"km/h'
    '"}},{"time":"2025-10-25T13:20:00Z","temperature":{"value":-1.6,"unit":"°C"},"wind":{"speed":39,"gust'
    '":66,"direction":270,"unit":"km/h"}},{"time":"2025-10-25T13:30:00Z","temperature":{"value":-1.6,"uni'
    't":"°C"},"wind":{"speed":39,"gust":64,"direction":280,"unit":"km/h"}},{"time":"2025-10-25T13:40:00Z"'
    ',"temperature":{"value":-1.3,"unit":"°C"},"wind":{"speed":40,"gust":61,"direction":275,"unit":"km/h"'
    '}},{"time":"2025-10-25T13:50:00Z","temperature":{"value":-1.5,"unit":"°C"},"wind":{"speed":42,"gust"'
    ':66,"direction":300,"unit":"km/h"}},{"time":"2025-10-25T14:00:00Z","temperature":{"value":-1.7,"unit'
    '":"°C"},"wind":{"speed":43,"gust":65,"direction":285,"unit":"km/h"}},{"time":"2025-10-25T14:10:00Z",'
    '"temperature":{"value":-1.2,"unit":"°C"},"wind":{"speed":42,"gust":66,"direction":265,"unit":"km/h"}'
    '},{"time":"2025-10-25T14:20:00Z","temperature":{"value":-1.7,"unit":"°C"},"wind":{"speed":32,"gust":'
    '52,"direction":290,"unit":"km/h"}},{"time":"2025-10-25T14:30:00Z","temperature":{"value":-2.0,"unit"'
    ':"°C"},"wind":{"speed":40,"gust":60,"direction":290,"unit":"km/h"}},{"time":"2025-10-25T14:40:00Z","'
    'temperature":{"value":-1.5,"unit":"°C"},"wind":{"speed":35,"gust":58,"direction":285,"unit":"km/h"}}'
    ',{"time":"2025-10-25T14:50:00Z","temperature":{"value":-1.6,"unit":"°C"},"wind":{"speed":47,"gust":8'
    '0,"direction":290,"unit":"km/h"}},{"time":"2025-10-25T15:00:00Z","temperature":{"value":-1.4,"unit":'
    '"°C"},"wind":{"speed":36,"gust":58,"direction":295,"unit":"km/h"}},{"time":"2025-10-25T15:10:00Z","t'
    'emperature":{"value":-1.6,"unit":"°C"},"wind":{"speed":49,"gust":70,"direction":295,"unit":"km/h"}},'
    '{"time":"2025-10-25T15:20:00Z","temperature":{"value":-1.4,"unit":"°C"},"wind":{"speed":34,"gust":53'
    ',"direction":295,"unit":"km/h"}},{"time":"2025-10-25T15:30:00Z","temperature":{"value":-2.0,"unit":"'
    '°C"},"wind":{"speed":42,"gust":60,"direction":295,"unit":"km/h"}},{"time":"2025-10-25T15:40:00Z","te'
    'mperature":{"value":-1.7,"unit":"°C"},"wind":{"speed":33,"gust":54,"direction":295,"unit":"km/h"}},{'
    '"time":"2025-10-25T15:50:00Z","temperature":{"value":-1.5,"unit":"°C"},"wind":{"speed":41,"gust":64,'
    '"direction":290,"unit":"km/h"}},{"time":"2025-10-25T16:00:00Z","temperature":{"value":-1.8,"unit":"°'
    'C"},"wind":{"speed":45,"gust":74,"direction":280,"unit":"km/h"}}],"next":"c7Hq2"},"c7Hq2":{"station"'
    ':"HFN","count":25,"data":[{"time":"2025-10-25T16:00:00Z","temperature":{"value":-1.8,"unit":"°C"},"w'
    'ind":{"speed":45,"gust":74,"direction":280,"unit":"km/h"}},{"time":"2025-10-25T16:10:00Z","temperatu'
    're":{"value":-1.3,"unit":"°C"},"wind":{"speed":39,"gust":58,"direction":290,"unit":"km/h"}},{"time":'
    '"2025-10-25T16:20:00Z","temperature":{"value":-2.0,"unit":"°C"},"wind":{"speed":42,"gust":69,"direct'
    'ion":290,"unit":"km/h"}},{"time":"2025-10-25T16:30:00Z","temperature":{"value":-1.5,"unit":"°C"},"wi'
    'nd":{"speed":40,"gust":69,"direction":265,"unit":"km/h"}},{"time":"2025-10-25T16:40:00Z","temperatur'
    'e":{"value":-1.7,"unit":"°C"},"wind":{"speed":45,"gust":68,"direction":275,"unit":"km/h"}},{"time":"'
    '2025-10-25T16:50:00Z","temperature":{"value":-1.8,"unit":"°C"},"wind":{"speed":40,"gust":64,"directi'
    'on":265,"unit":"km/h"}},{"time":"2025-10-25T17:00:00Z","temperature":{"value":-1.5,"unit":"°C"},"win'
    'd":{"speed":39,"gust":64,"direction":275,"unit":"km/h"}},{"time":"2025-10-25T17:10:00Z","temperature'
    '":{"value":-1.7,"unit":"°C"},"wind":{"speed":42,"gust":67,"direction":295,"unit":"km/h"}},{"time":"2'
    '025-10-25T17:20:00Z","temperature":{"value":-1.7,"unit":"°C"},"wind":{"speed":43,"gust":68,"directio'
    'n":290,"unit":"km/h"}},{"time":"2025-10-25T17:30:00Z","temperature":{"value":-1.3,"unit":"°C"},"wind'
    '":{"speed":41,"gust":68,"direction":275,"unit":"km/h"}},{"time":"2025-10-25T17:40:00Z","temperature"'
    ':{"value":-1.2,"unit":"°C"},"wind":{"speed":49,"gust":73,"direction":285,"unit":"km/h"}},{"time":"20'
    '25-10-25T17:50:00Z","temperature":{"value":-1.9,"unit":"°C"},"wind":{"speed":44,"gust":68,"direction'
    '":285,"unit":"km/h"}},{"time":"2025-10-25T18:00:00Z","temperature":{"value":-1.8,"unit":"°C"},"wind"'
    ':{"speed":47,"gust":73,"direction":280,"unit":"km/h"}},{"time":"2025-10-25T18:10:00Z","temperature":'
    '{"value":-2.0,"unit":"°C"},"wind":{"speed":47,"gust":73,"direction":275,"unit":"km/h"}},{"time":"202'
    '5-10-25T18:20:00Z","temperature":{"value":-2.1,"unit":"°C"},"wind":{"speed":44,"gust":66,"direction"'
    ':285,"unit":"km/h"}},{"time":"2025-10-25T18:30:00Z","temperature":{"value":-1.6,"unit":"°C"},"wind":'
    '{"speed":41,"gust":68,"direction":290,"unit":"km/h"}},{"time":"2025-10-25T18:40:00Z","temperature":{'
    '"value":-1.8,"unit":"°C"},"wind":{"speed":52,"gust":79,"direction":285,"unit":"km/h"}},{"time":"2025'
    '-10-25T18:50:00Z","temperature":{"value":-1.6,"unit":"°C"},"wind":{"speed":56,"gust":80,"direction":'
    '290,"unit":"km/h"}},{"time":"2025-10-25T19:00:00Z","temperature":{"value":-2.1,"unit":"°C"},"wind":{'
    '"speed":56,"gust":85,"direction":305,"unit":"km/h"}},{"time":"2025-10-25T19:10:00Z","temperature":{"'
    'value":-1.6,"unit":"°C"},"wind":{"speed":47,"gust":67,"direction":295,"unit":"km/h"}},{"time":"2025-'
    '10-25T19:20:00Z","temperature":{"value":-1.9,"unit":"°C"},"wind":{"speed":53,"gust":86,"direction":2'
    '95,"unit":"km/h"}},{"time":"2025-10-25T19:30:00Z","temperature":{"value":-2.2,"unit":"°C"},"wind":{"'
    'speed":42,"gust":71,"direction":275,"unit":"km/h"}},{"time":"2025-10-25T19:40:00Z","temperature":{"v'
    'alue":-2.1,"unit":"°C"},"wind":{"speed":51,"gust":87,"direction":305,"unit":"km/h"}},{"time":"2025-1'
    '0-25T19:50:00Z","temperature":{"value":-1.4,"unit":"°C"},"wind":{"speed":49,"gust":75,"direction":28'
    '5,"unit":"km/h"}},{"time":"2025-10-25T20:00:00Z","temperature":{"value":-1.9,"unit":"°C"},"wind":{"s'
    'peed":63,"gust":101,"direction":290,"unit":"km/h"}}],"next":"c9Lm4"},"c9Lm4":{"station":"HFN","count'
    '":25,"data":[{"time":"2025-10-25T20:00:00Z","temperature":{"value":-1.9,"unit":"°C"},"wind":{"speed"'
    ':63,"gust":101,"direction":290,"unit":"km/h"}},{"time":"2025-10-25T20:10:00Z","temperature":{"value"'
    ':-1.8,"unit":"°C"},"wind":{"speed":56,"gust":91,"direction":255,"unit":"km/h"}},{"time":"2025-10-25T'
    '20:20:00Z","temperature":{"value":-2.1,"unit":"°C"},"wind":{"speed":76,"gust":112,"direction":275,"u'
    'nit":"km/h"}},{"time":"2025-10-25T20:30:00Z","temperature":{"value":-2.5,"unit":"°C"},"wind":{"speed'
    '":62,"gust":104,"direction":285,"unit":"km/h"}},{"time":"2025-10-25T20:40:00Z","temperature":{"value'
    '":-1.9,"unit":"°C"},"wind":{"speed":66,"gust":111,"direction":275,"unit":"km/h"}},{"time":"2025-10-2'
    '5T20:50:00Z","temperature":{"value":-2.1,"unit":"°C"},"wind":{"speed":66,"gust":113,"direction":280,'
    '"unit":"km/h"}},{"time":"2025-10-25T21:00:00Z","temperature":{"value":-2.2,"unit":"°C"},"wind":{"spe'
    'ed":78,"gust":124,"direction":280,"unit":"km/h"}},{"time":"2025-10-25T21:10:00Z","temperature":{"val'
    'ue":-2.3,"unit":"°C"},"wind":{"speed":72,"gust":117,"direction":305,"unit":"km/h"}},{"time":"2025-10'
    '-25T21:20:00Z","temperature":{"value":-2.3,"unit":"°C"},"wind":{"speed":76,"gust":115,"direction":28'
    '0,"unit":"km/h"}},{"time":"2025-10-25T21:30:00Z","temperature":{"value":-2.4,"unit":"°C"},"wind":{"s'
    'peed":69,"gust":119,"direction":275,"unit":"km/h"}},{"time":"2025-10-25T21:40:00Z","temperature":{"v'
    'alue":-3.1,"unit":"°C"},"wind":{"speed":85,"gust":125,"direction":290,"unit":"km/h"}},{"time":"2025-'
    '10-25T21:50:00Z","temperature":{"value":-2.2,"unit":"°C"},"wind":{"speed":94,"gust":135,"direction":'
    '275,"unit":"km/h"}},{"time":"2025-10-25T22:00:00Z","temperature":{"value":-2.5,"unit":"°C"},"wind":{'
    '"speed":92,"gust":141,"direction":300,"unit":"km/h"}},{"time":"2025-10-25T22:10:00Z","temperature":{'
    '"value":-3.1,"unit":"°C"},"wind":{"speed":92,"gust":142,"direction":275,"unit":"km/h"}},{"time":"202'
    '5-10-25T22:20:00Z","temperature":{"value":-2.9,"unit":"°C"},"wind":{"speed":102,"gust":148,"directio'
    'n":290,"unit":"km/h"}},{"time":"2025-10-25T22:30:00Z","temperature":{"value":-3.5,"unit":"°C"},"wind'
    '":{"speed":95,"gust":161,"direction":275,"unit":"km/h"}},{"time":"2025-10-25T22:40:00Z","temperature'
    '":{"value":-3.2,"unit":"°C"},"wind":{"speed":97,"gust":145,"direction":285,"unit":"km/h"}},{"time":"'
    '2025-10-25T22:50:00Z","temperature":{"value":-3.2,"unit":"°C"},"wind":{"speed":108,"gust":157,"direc'
    'tion":295,"unit":"km/h"}},{"time":"2025-10-25T23:00:00Z","temperature":{"value":-3.0,"unit":"°C"},"w'
    'ind":{"speed":101,"gust":170,"direction":280,"unit":"km/h"}},{"time":"2025-10-25T23:10:00Z","tempera'
    'ture":{"value":-3.5,"unit":"°C"},"wind":{"speed":109,"gust":161,"direction":305,"unit":"km/h"}},{"ti'
    'me":"2025-10-25T23:20:00Z","temperature":{"value":-3.7,"unit":"°C"},"wind":{"speed":111,"gust":178,"'
    'direction":305,"unit":"km/h"}},{"time":"2025-10-25T23:30:00Z","temperature":{"value":-3.8,"unit":"°C'
    '"},"wind":{"speed":103,"gust":172,"direction":285,"unit":"km/h"}},{"time":"2025-10-25T23:40:00Z","te'
    'mperature":{"value":-3.9,"unit":"°C"},"wind":{"speed":102,"gust":174,"direction":290,"unit":"km/h"}}'
    ',{"time":"2025-10-25T23:50:00Z","temperature":{"value":-4.1,"unit":"°C"},"wind":{"speed":125,"gust":'
    '179,"direction":275,"unit":"km/h"}},{"time":"2025-10-26T00:00:00Z","temperature":{"value":-4.0,"unit'
    '":"°C"},"wind":{"speed":125,"gust":184,"direction":305,"unit":"km/h"}}],"next":"cB3x8"},"cB3x8":{"st'
    'ation":"HFN","count":25,"data":[{"time":"2025-10-26T00:00:00Z","temperature":{"value":-4.0,"unit":"°'
    'C"},"wind":{"speed":125,"gust":184,"direction":305,"unit":"km/h"}},{"time":"2025-10-26T00:10:00Z","t'
    'emperature":{"value":-4.2,"unit":"°C"},"wind":{"speed":122,"gust":183,"direction":310,"unit":"km/h"}'
    '},{"time":"2025-10-26T00:20:00Z","temperature":{"value":-4.4,"unit":"°C"},"wind":{"speed":128,"gust"'
    ':196,"direction":295,"unit":"km/h"}},{"time":"2025-10-26T00:30:00Z","temperature":{"value":-4.5,"uni'
    't":"°C"},"wind":{"speed":114,"gust":186,"direction":305,"unit":"km/h"}},{"time":"2025-10-26T00:40:00'
    'Z","temperature":{"value":-4.1,"unit":"°C"},"wind":{"speed":125,"gust":196,"direction":290,"unit":"k'
    'm/h"}},{"time":"2025-10-26T00:50:00Z","temperature":{"value":-5.2,"unit":"°C"},"wind":{"speed":122,"'
    'gust":205,"direction":280,"unit":"km/h"}},{"time":"2025-10-26T01:00:00Z","temperature":{"value":-4.7'
    ',"unit":"°C"},"wind":{"speed":111,"gust":189,"direction":300,"unit":"km/h"}},{"time":"2025-10-26T01:'
    '10:00Z","temperature":{"value":-5.5,"unit":"°C"},"wind":{"speed":131,"gust":196,"direction":265,"uni'
    't":"km/h"}},{"time":"2025-10-26T01:20:00Z","temperature":{"value":-4.3,"unit":"°C"},"wind":{"speed":'
    '125,"gust":196,"direction":275,"unit":"km/h"}},{"time":"2025-10-26T01:30:00Z","temperature":{"value"'
    ':-5.6,"unit":"°C"},"wind":{"speed":139,"gust":201,"direction":285,"unit":"km/h"}},{"time":"2025-10-2'
    '6T01:40:00Z","temperature":{"value":-5.6,"unit":"°C"},"wind":{"speed":129,"gust":214,"direction":260'
    ',"unit":"km/h"}},{"time":"2025-10-26T01:50:00Z","temperature":{"value":-5.6,"unit":"°C"},"wind":{"sp'
    'eed":134,"gust":209,"direction":295,"unit":"km/h"}},{"time":"2025-10-26T02:00:00Z","temperature":{"v'
    'alue":-5.7,"unit":"°C"},"wind":{"speed":124,"gust":187,"direction":295,"unit":"km/h"}},{"time":"2025'
    '-10-26T02:10:00Z","temperature":{"value":-6.3,"unit":"°C"},"wind":{"speed":117,"gust":187,"direction'
    '":280,"unit":"km/h"}},{"time":"2025-10-26T02:20:00Z","temperature":{"value":-5.6,"unit":"°C"},"wind"'
    ':{"speed":119,"gust":189,"direction":285,"unit":"km/h"}},{"time":"2025-10-26T02:30:00Z","temperature'
    '":{"value":-6.3,"unit":"°C"},"wind":{"speed":120,"gust":172,"direction":275,"unit":"km/h"}},{"time":'
    '"2025-10-26T02:40:00Z","temperature":{"value":-6.2,"unit":"°C"},"wind":{"speed":104,"gust":173,"dire'
    'ction":285,"unit":"km/h"}},{"time":"2025-10-26T02:50:00Z","temperature":{"value":-5.9,"unit":"°C"},"'
    'wind":{"speed":107,"gust":175,"direction":280,"unit":"km/h"}},{"time":"2025-10-26T03:00:00Z","temper'
    'ature":{"value":-6.8,"unit":"°C"},"wind":{"speed":105,"gust":160,"direction":295,"unit":"km/h"}},{"t'
    'ime":"2025-10-26T03:10:00Z","temperature":{"value":-6.3,"unit":"°C"},"wind":{"speed":110,"gust":164,'
    '"direction":285,"unit":"km/h"}},{"time":"2025-10-26T03:20:00Z","temperature":{"value":-6.3,"unit":"°'
    'C"},"wind":{"speed":92,"gust":139,"direction":295,"unit":"km/h"}},{"time":"2025-10-26T03:30:00Z","te'
    'mperature":{"value":-6.8,"unit":"°C"},"wind":{"speed":99,"gust":156,"direction":255,"unit":"km/h"}},'
    '{"time":"2025-10-26T03:40:00Z","temperature":{"value":-7.2,"unit":"°C"},"wind":{"speed":82,"gust":13'
    '8,"direction":270,"unit":"km/h"}},{"time":"2025-10-26T03:50:00Z","temperature":{"value":-6.5,"unit":'
    '"°C"},"wind":{"speed":77,"gust":133,"direction":285,"unit":"km/h"}},{"time":"2025-10-26T04:00:00Z","'
    'temperature":{"value":-6.8,"unit":"°C"},"wind":{"speed":80,"gust":137,"direction":320,"unit":"km/h"}'
    '}],"next":"cF6k1"},"cF6k1":{"station":"HFN","count":25,"data":[{"time":"2025-10-26T04:00:00Z","tempe'
    'rature":{"value":-6.8,"unit":"°C"},"wind":{"speed":80,"gust":137,"direction":320,"unit":"km/h"}},{"t'
    'ime":"2025-10-26T04:10:00Z","temperature":{"value":-7.4,"unit":"°C"},"wind":{"speed":92,"gust":132,"'
    'direction":270,"unit":"km/h"}},{"time":"2025-10-26T04:20:00Z","temperature":{"value":-7.4,"unit":"°C'
    '"},"wind":{"speed":76,"gust":130,"direction":310,"unit":"km/h"}},{"time":"2025-10-26T04:30:00Z","tem'
    'perature":{"value":-7.2,"unit":"°C"},"wind":{"speed":67,"gust":111,"direction":290,"unit":"km/h"}},{'
    '"time":"2025-10-26T04:40:00Z","temperature":{"value":-7.3,"unit":"°C"},"wind":{"speed":72,"gust":115'
    ',"direction":300,"unit":"km/h"}},{"time":"2025-10-26T04:50:00Z","temperature":{"value":-7.8,"unit":"'
    '°C"},"wind":{"speed":79,"gust":129,"direction":280,"unit":"km/h"}},{"time":"2025-10-26T05:00:00Z","t'
    'emperature":{"value":-7.7,"unit":"°C"},"wind":{"speed":67,"gust":114,"direction":290,"unit":"km/h"}}'
    ',{"time":"2025-10-26T05:10:00Z","temperature":{"value":-7.3,"unit":"°C"},"wind":{"speed":71,"gust":1'
    '03,"direction":285,"unit":"km/h"}},{"time":"2025-10-26T05:20:00Z","temperature":{"value":-7.6,"unit"'
    ':"°C"},"wind":{"speed":70,"gust":110,"direction":280,"unit":"km/h"}},{"time":"2025-10-26T05:30:00Z",'
    '"temperature":{"value":-8.5,"unit":"°C"},"wind":{"speed":70,"gust":101,"direction":280,"unit":"km/h"'
    '}},{"time":"2025-10-26T05:40:00Z","temperature":{"value":-7.1,"unit":"°C"},"wind":{"speed":66,"gust"'
    ':104,"direction":285,"unit":"km/h"}},{"time":"2025-10-26T05:50:00Z","temperature":{"value":-7.8,"uni'
    't":"°C"},"wind":{"speed":60,"gust":94,"direction":290,"unit":"km/h"}},{"time":"2025-10-26T06:00:00Z"'
    ',"temperature":{"value":-8.0,"unit":"°C"},"wind":{"speed":70,"gust":104,"direction":290,"unit":"km/h'
    '"}},{"time":"2025-10-26T06:10:00Z","temperature":{"value":-8.0,"unit":"°C"},"wind":{"speed":54,"gust'
    '":91,"direction":275,"unit":"km/h"}},{"time":"2025-10-26T06:20:00Z","temperature":{"value":-7.8,"uni'
    't":"°C"},"wind":{"speed":60,"gust":90,"direction":290,"unit":"km/h"}},{"time":"2025-10-26T06:30:00Z"'
    ',"temperature":{"value":-8.3,"unit":"°C"},"wind":{"speed":47,"gust":74,"direction":285,"unit":"km/h"'
    '}},{"time":"2025-10-26T06:40:00Z","temperature":{"value":-8.1,"unit":"°C"},"wind":{"speed":47,"gust"'
    ':77,"direction":265,"unit":"km/h"}},{"time":"2025-10-26T06:50:00Z","temperature":{"value":-7.9,"unit'
    '":"°C"},"wind":{"speed":57,"gust":87,"direction":300,"unit":"km/h"}},{"time":"2025-10-26T07:00:00Z",'
    '"temperature":{"value":-7.9,"unit":"°C"},"wind":{"speed":47,"gust":74,"direction":290,"unit":"km/h"}'
    '},{"time":"2025-10-26T07:10:00Z","temperature":{"value":-8.4,"unit":"°C"},"wind":{"speed":52,"gust":'
    '83,"direction":290,"unit":"km/h"}},{"time":"2025-10-26T07:20:00Z","temperature":{"value":-8.1,"unit"'
    ':"°C"},"wind":{"speed":45,"gust":65,"direction":295,"unit":"km/h"}},{"time":"2025-10-26T07:30:00Z","'
    'temperature":{"value":-8.0,"unit":"°C"},"wind":{"speed":48,"gust":73,"direction":285,"unit":"km/h"}}'
    ',{"time":"2025-10-26T07:40:00Z","temperature":{"value":-8.3,"unit":"°C"},"wind":{"speed":49,"gust":7'
    '7,"direction":275,"unit":"km/h"}},{"time":"2025-10-26T07:50:00Z","temperature":{"value":-7.7,"unit":'
    '"°C"},"wind":{"speed":50,"gust":72,"direction":285,"unit":"km/h"}},{"time":"2025-10-26T08:00:00Z","t'
    'emperature":{"value":-7.9,"unit":"°C"},"wind":{"speed":45,"gust":68,"direction":280,"unit":"km/h"}}]'
    ',"next":"cR2w5"},"cR2w5":{"station":"HFN","count":24,"data":[{"time":"2025-10-26T08:00:00Z","tempera'
    'ture":{"value":-7.9,"unit":"°C"},"wind":{"speed":45,"gust":68,"direction":280,"unit":"km/h"}},{"time'
    '":"2025-10-26T08:10:00Z","temperature":{"value":-8.5,"unit":"°C"},"wind":{"speed":43,"gust":74,"dire'
    'ction":295,"unit":"km/h"}},{"time":"2025-10-26T08:20:00Z","temperature":{"value":-8.4,"unit":"°C"},"'
    'wind":{"speed":53,"gust":79,"direction":275,"unit":"km/h"}},{"time":"2025-10-26T08:30:00Z","temperat'
    'ure":{"value":-8.6,"unit":"°C"},"wind":{"speed":47,"gust":70,"direction":295,"unit":"km/h"}},{"time"'
    ':"2025-10-26T08:40:00Z","temperature":{"value":-8.3,"unit":"°C"},"wind":{"speed":50,"gust":76,"direc'
    'tion":265,"unit":"km/h"}},{"time":"2025-10-26T08:50:00Z","temperature":{"value":-8.3,"unit":"°C"},"w'
    'ind":{"speed":46,"gust":72,"direction":290,"unit":"km/h"}},{"time":"2025-10-26T09:00:00Z","temperatu'
    're":{"value":-8.3,"unit":"°C"},"wind":{"speed":40,"gust":62,"direction":285,"unit":"km/h"}},{"time":'
    '"2025-10-26T09:10:00Z","temperature":{"value":-8.3,"unit":"°C"},"wind":{"speed":43,"gust":67,"direct'
    'ion":295,"unit":"km/h"}},{"time":"2025-10-26T09:20:00Z","temperature":{"value":-8.3,"unit":"°C"},"wi'
    'nd":{"speed":51,"gust":74,"direction":295,"unit":"km/h"}},{"time":"2025-10-26T09:30:00Z","temperatur'
    'e":{"value":-8.7,"unit":"°C"},"wind":{"speed":35,"gust":57,"direction":285,"unit":"km/h"}},{"time":"'
    '2025-10-26T09:40:00Z","temperature":{"value":-7.7,"unit":"°C"},"wind":{"speed":37,"gust":57,"directi'
    'on":295,"unit":"km/h"}},{"time":"2025-10-26T09:50:00Z","temperature":{"value":-8.6,"unit":"°C"},"win'
    'd":{"speed":35,"gust":60,"direction":290,"unit":"km/h"}},{"time":"2025-10-26T10:00:00Z","temperature'
    '":{"value":-8.3,"unit":"°C"},"wind":{"speed":32,"gust":49,"direction":310,"unit":"km/h"}},{"time":"2'
    '025-10-26T10:10:00Z","temperature":{"value":-8.8,"unit":"°C"},"wind":{"speed":37,"gust":62,"directio'
    'n":280,"unit":"km/h"}},{"time":"2025-10-26T10:20:00Z","temperature":{"value":-8.2,"unit":"°C"},"wind'
    '":{"speed":40,"gust":68,"direction":285,"unit":"km/h"}},{"time":"2025-10-26T10:30:00Z","temperature"'
    ':{"value":-8.5,"unit":"°C"},"wind":{"speed":38,"gust":63,"direction":295,"unit":"km/h"}},{"time":"20'
    '25-10-26T10:40:00Z","temperature":{"value":-8.4,"unit":"°C"},"wind":{"speed":34,"gust":53,"direction'
    '":295,"unit":"km/h"}},{"time":"2025-10-26T10:50:00Z","temperature":{"value":-8.2,"unit":"°C"},"wind"'
    ':{"speed":33,"gust":49,"direction":270,"unit":"km/h"}},{"time":"2025-10-26T11:00:00Z","temperature":'
    '{"value":-8.5,"unit":"°C"},"wind":{"speed":38,"gust":64,"direction":265,"unit":"km/h"}},{"time":"202'
    '5-10-26T11:10:00Z","temperature":{"value":-8.1,"unit":"°C"},"wind":{"speed":39,"gust":67,"direction"'
    ':300,"unit":"km/h"}},{"time":"2025-10-26T11:20:00Z","temperature":{"value":-8.2,"unit":"°C"},"wind":'
    '{"speed":40,"gust":69,"direction":280,"unit":"km/h"}},{"time":"2025-10-26T11:30:00Z","temperature":{'
    '"value":-8.2,"unit":"°C"},"wind":{"speed":36,"gust":61,"direction":280,"unit":"km/h"}},{"time":"2025'
    '-10-26T11:40:00Z","temperature":{"value":-8.3,"unit":"°C"},"wind":{"speed":33,"gust":52,"direction":'
    '285,"unit":"km/h"}},{"time":"2025-10-26T11:50:00Z","temperature":{"value":-8.0,"unit":"°C"},"wind":{'
    '"speed":43,"gust":63,"direction":275,"unit":"km/h"}}],"next":null}}'
))


def api_get(cursor=None):
    """One page of the station API: api_get() for the first page, api_get(cursor) for the next ones."""
    key = "" if cursor is None else cursor
    if key not in _PAGES:
        raise ValueError(f"400 Bad Request: unknown cursor {cursor!r}")
    return _copy.deepcopy(_PAGES[key])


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


def _mast_check(obs, n_records, peak_gust, record_gust, record_time):
    """The mast: every record once, the highest gust of all, and the highest gust the committee accepts."""
    import pandas as _pd
    problems = []
    if not isinstance(obs, _pd.DataFrame):
        problems.append("obs should be a DataFrame with one row per 10-minute record. / obs soll ein DataFrame mit einer Zeile pro 10-Minuten-Datensatz sein.")
    elif not any("gust" in str(c) for c in obs.columns):
        problems.append("obs has no gust column: flatten the nested records so that each value gets its own column. / obs hat keine Spalte mit den Böen: Macht die verschachtelten Datensätze flach, sodass jeder Wert eine eigene Spalte bekommt.")
    elif len(obs) == 25:
        problems.append("obs only holds the first page. Follow the cursor in next until there is no next page. / obs enthält nur die erste Seite. Folgt dem Cursor in next, bis es keine nächste Seite mehr gibt.")
    elif len(obs) == 149:
        problems.append("obs has 149 rows, but some records are in it twice: each page starts with the last record of the page before. / obs hat 149 Zeilen, aber manche Datensätze stehen doppelt darin: Jede Seite beginnt mit dem letzten Datensatz der Seite davor.")
    elif len(obs) != 144:
        problems.append("obs should have one row per 10-minute record of all pages, each record once. / obs soll eine Zeile pro 10-Minuten-Datensatz aller Seiten haben, jeden Datensatz einmal.")
    if not _is_num(n_records) or int(n_records) != 144:
        problems.append("n_records is off: how many different 10-minute records do all pages hold together? / n_records stimmt nicht: Wie viele verschiedene 10-Minuten-Datensätze enthalten alle Seiten zusammen?")
    if not _is_num(peak_gust) or abs(peak_gust - 214) > 0.01:
        if _is_num(peak_gust) and abs(peak_gust - 80) < 0.01:
            problems.append("peak_gust is the highest gust of the first page only. / peak_gust ist die höchste Böe nur der ersten Seite.")
        else:
            problems.append("peak_gust is off: the highest gust in all records, in km/h. / peak_gust stimmt nicht: die höchste Böe in allen Datensätzen, in km/h.")
    if not _is_num(record_gust) or abs(record_gust - 205) > 0.01:
        if _is_num(record_gust) and abs(record_gust - 214) < 0.01:
            problems.append("record_gust is the highest gust of all. Does the committee accept every reading? / record_gust ist die höchste Böe überhaupt. Erkennt die Kommission jede Messung an?")
        elif _is_num(record_gust) and abs(record_gust - 209) < 0.01:
            problems.append("record_gust leaves out only one reading. Look again at how much time around the disturbance doesn't count. / record_gust lässt nur eine Messung weg. Schaut noch einmal, wie viel Zeit um die Störung herum nicht zählt.")
        else:
            problems.append("record_gust is off: the highest gust the committee accepts, in km/h. / record_gust stimmt nicht: die höchste Böe, die die Kommission anerkennt, in km/h.")
    t = _utc(record_time)
    if t is None:
        problems.append("record_time should be the time of record_gust, e.g. a Timestamp. / record_time soll die Zeit von record_gust sein, z. B. ein Timestamp.")
    elif t != _pd.Timestamp("2025-10-26 00:50", tz="UTC"):
        problems.append("record_time is off: when, in UTC, was record_gust measured? / record_time stimmt nicht: Wann, in UTC, wurde record_gust gemessen?")
    return _verdict(problems)

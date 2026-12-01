"""Zones of opposition support and macro-regions of Stalin's terror (source: the map slide of the author's
focus tree deck and the design document on the political focuses and decisions).

Edit the lists, then run _dev/build.py: it regenerates the scripted triggers and decisions.
Every state of the 1936 USSR must be in exactly one zone and one macro-region (build.py checks it).
"""

# zone -> (weight, political power cost, paranoia when recruiting)
ZONE_RULES = {
    'red': (5, 25, 15),
    'yellow': (3, 15, 10),
    'green': (2, 10, 5),
    'blue': (1, 5, 1),
}

ZONES = {
    'red': [
        219,  # Moscow / Москва
        195,  # Leningrad / Ленинград
        202,  # Kiev / Киев
    ],
    'yellow': [
        137,  # Crimea / Крым
        192,  # Odessa / Одесса
        193,  # Chernigov / Чернигов
        194,  # Mozyr / Мозырь
        196,  # Kherson / Херсон
        197,  # Mykolaiv / Николаев
        198,  # Vinnytsia / Винница
        199,  # Proskuriv / Проскуров
        200,  # Zaporozhe / Запорожье
        201,  # Zhytomyr / Житомир
        203,  # Cherkasy / Черкассы
        204,  # Bobruysk / Бобруйск
        205,  # Kaluga / Калуга
        206,  # Minsk / Минск
        207,  # Vitebsk / Витебск
        208,  # Luga / Луга
        209,  # Pskov / Псков
        210,  # Nevel / Невель
        217,  # Stalingrad / Сталинград
        218,  # Rostov / Ростов
        220,  # Kursk / Курск
        221,  # Kharkov / Харьков
        222,  # Orel / Орёл
        223,  # Tula / Тула
        224,  # Bryansk / Брянск
        225,  # Sumy / Сумы
        226,  # Dnipropetrovsk / Днепропетровск
        227,  # Stalino / Сталино
        228,  # Voroshilovgrad / Ворошиловград
        229,  # Azerbaijan / Азербайджан
        230,  # Armenia / Армения
        231,  # Georgia / Грузия
        232,  # Dagestan / Дагестан
        233,  # Sochi / Сочи
        234,  # Krasnodar / Краснодар
        235,  # Stavropol / Ставрополь
        236,  # Astrakhan / Астрахань
        237,  # Kalmykia / Элиста
        238,  # Volgodonsk / Волгодонск
        239,  # Saratov / Саратов
        240,  # Belgorod / Белгород
        241,  # Gomel / Гомель
        242,  # Smolensk / Смоленск
        243,  # Roslavl / Рославль
        244,  # Volkhov / Волхов
        245,  # Millerovo / Миллерово
        246,  # Rzhev / Ржев
        247,  # Kalinin / Калинин
        248,  # Yaroslavl / Ярославль
        249,  # Kazan / Казань
        250,  # Ulyanovsky / Ульяновск
        251,  # Kuybyshev / Куйбышев
        252,  # Gorky / Горький
        253,  # Ivanovo / Иваново
        254,  # Ryazan / Рязань
        255,  # Penza / Пенза
        256,  # Chuvashia / Чебоксары
        257,  # Tambov / Тамбов
        258,  # Lipetsk / Липецк
        259,  # Poltava / Полтава
        260,  # Voronezh / Воронеж
        263,  # Novgorod / Новгород
        264,  # Tikhvin / Тихвин
        265,  # Mikhaylovka / Михайловка
        398,  # Perm / Пермь
        399,  # Udmurtia / Удмуртия
        400,  # Kirov / Киров
        401,  # Balakovo / Балаково
        405,  # Tashkent / Ташкент
        408,  # Vladivostok / Владивосток
        409,  # Khabarovsk / Хабаровск
        572,  # Chelyabinsk / Челябинск
        573,  # Zlatoust / Златоуст
        586,  # Alma-Ata / Алма-Ата
        651,  # Ufa / Уфа
        653,  # Sverdlovsk / Свердловск
        732,  # Pamir / Памир
        821,  # Chechnya-Ingushetia / Чечено-Ингушетия
        826,  # Abkhazia / Абхазия
        827,  # Kabardino-Balkaria / Кабардино-Балкария
        828,  # North Ossetia / Северная Осетия
        829,  # Engels-Marxstadt / Карл-Маркс-Штадт
        833,  # Mari El / Марий Эл
        834,  # Balta-Tiraspol / Балта-Тирасполь
    ],
    'green': [
        40,  # Altai Krai / Алтайский край
        213,  # Murmansk / Мурманск
        214,  # Arkhangelsk / Архангельск
        215,  # Onega / Онега
        216,  # Olonets / Олонец
        351,  # Vologda / Вологда
        397,  # Syktyvkar / Сыктывкар
        402,  # Akhtubinsk / Ахтубинск
        403,  # Tyumen / Тюмень
        404,  # Kyzyl Orda / Кзыл-Орда
        406,  # Guryev / Гурьев
        407,  # Ural'sk / Уральск
        560,  # Nikolayevsk / Николаевск
        561,  # Amur / Амур
        563,  # Chita / Чита
        564,  # Buryatia / Бурятия
        566,  # Irkutsk / Иркутск
        567,  # Bratsk / Братск
        568,  # Krasnoyarsk / Красноярск
        569,  # Khakassia / Хакасия
        570,  # Novosibirsk / Новосибирск
        571,  # Omsk / Омск
        578,  # Tomsk / Томск
        582,  # Magnitogorsk / Магнитогорск
        583,  # Kostanay / Костанай
        584,  # Ashkhabad / Ашхабад
        585,  # Navoi / Навои
        587,  # Ust Urt / Усть-Урт
        588,  # Semipalatinsk / Семипалатинск
        589,  # Ayaguz / Аягуз
        590,  # Akmolinsk / Акмолинск
        652,  # Orenburg / Оренбург
        654,  # Oyrot Region / Ойратский регион
        655,  # North Sakhalin / Северный Сахалин
        657,  # Birobidzhan / Биробиджан
        742,  # Stalinabad / Сталинабад
        823,  # Karakalpakstan / Каракалпакстан
        830,  # Bukhara / Бухара
        831,  # Khiva / Хива
        832,  # Tashauz / Дашогуз
        879,  # Kargopol / Каргополь
        880,  # Kotlas / Котлас
        881,  # Karagandy / Караганда
        882,  # Pavlodar / Павлодар
    ],
    'blue': [
        262,  # Pechora / Печора
        516,  # Dudinka / Дудинка
        562,  # Okhotsk / Охотск
        565,  # Bodaybo / Бодайбо
        574,  # Yakutsk / Якутск
        575,  # Kirensk / Киренск
        576,  # Yeniseisk / Енисейск
        577,  # Surgut / Сургут
        579,  # Salekhard / Салехард
        580,  # Tobolsk / Тобольск
        581,  # Northern Urals / Северный Урал
        637,  # Kamchatka / Камчатка
        644,  # Kolyma / Колыма
        822,  # Chukotka / Чукотка
        824,  # Yamalia / Ямал
        825,  # Nenets / Ненеция
        874,  # Magadan / Магадан
        875,  # Chukchi Peninsula / Чукотский полуостров
        876,  # Udachny / Удачный
        877,  # Verkhoyansk / Верхоянск
        878,  # Khatangsky / Хатангский район
    ],
}

# Stalin runs his terror only in the macro-regions where the opposition has started working
MACRO_REGIONS = {
    'ukraine': [
        137,  # Crimea / Крым
        192,  # Odessa / Одесса
        193,  # Chernigov / Чернигов
        196,  # Kherson / Херсон
        197,  # Mykolaiv / Николаев
        198,  # Vinnytsia / Винница
        199,  # Proskuriv / Проскуров
        200,  # Zaporozhe / Запорожье
        201,  # Zhytomyr / Житомир
        202,  # Kiev / Киев
        203,  # Cherkasy / Черкассы
        221,  # Kharkov / Харьков
        225,  # Sumy / Сумы
        226,  # Dnipropetrovsk / Днепропетровск
        227,  # Stalino / Сталино
        228,  # Voroshilovgrad / Ворошиловград
        259,  # Poltava / Полтава
        834,  # Balta-Tiraspol / Балта-Тирасполь
    ],
    'belarus': [
        194,  # Mozyr / Мозырь
        204,  # Bobruysk / Бобруйск
        206,  # Minsk / Минск
        207,  # Vitebsk / Витебск
        241,  # Gomel / Гомель
    ],
    'great_russia': [
        195,  # Leningrad / Ленинград
        205,  # Kaluga / Калуга
        208,  # Luga / Луга
        209,  # Pskov / Псков
        210,  # Nevel / Невель
        219,  # Moscow / Москва
        220,  # Kursk / Курск
        222,  # Orel / Орёл
        223,  # Tula / Тула
        224,  # Bryansk / Брянск
        240,  # Belgorod / Белгород
        242,  # Smolensk / Смоленск
        243,  # Roslavl / Рославль
        244,  # Volkhov / Волхов
        246,  # Rzhev / Ржев
        247,  # Kalinin / Калинин
        248,  # Yaroslavl / Ярославль
        252,  # Gorky / Горький
        253,  # Ivanovo / Иваново
        254,  # Ryazan / Рязань
        255,  # Penza / Пенза
        257,  # Tambov / Тамбов
        258,  # Lipetsk / Липецк
        260,  # Voronezh / Воронеж
        263,  # Novgorod / Новгород
        264,  # Tikhvin / Тихвин
    ],
    'north': [
        213,  # Murmansk / Мурманск
        214,  # Arkhangelsk / Архангельск
        215,  # Onega / Онега
        216,  # Olonets / Олонец
        262,  # Pechora / Печора
        351,  # Vologda / Вологда
        397,  # Syktyvkar / Сыктывкар
        581,  # Northern Urals / Северный Урал
        825,  # Nenets / Ненеция
        879,  # Kargopol / Каргополь
        880,  # Kotlas / Котлас
    ],
    'volga': [
        217,  # Stalingrad / Сталинград
        236,  # Astrakhan / Астрахань
        239,  # Saratov / Саратов
        245,  # Millerovo / Миллерово
        249,  # Kazan / Казань
        250,  # Ulyanovsky / Ульяновск
        251,  # Kuybyshev / Куйбышев
        256,  # Chuvashia / Чебоксары
        265,  # Mikhaylovka / Михайловка
        398,  # Perm / Пермь
        399,  # Udmurtia / Удмуртия
        400,  # Kirov / Киров
        401,  # Balakovo / Балаково
        651,  # Ufa / Уфа
        652,  # Orenburg / Оренбург
        829,  # Engels-Marxstadt / Карл-Маркс-Штадт
        833,  # Mari El / Марий Эл
    ],
    'caucasus': [
        218,  # Rostov / Ростов
        229,  # Azerbaijan / Азербайджан
        230,  # Armenia / Армения
        231,  # Georgia / Грузия
        232,  # Dagestan / Дагестан
        233,  # Sochi / Сочи
        234,  # Krasnodar / Краснодар
        235,  # Stavropol / Ставрополь
        237,  # Kalmykia / Элиста
        238,  # Volgodonsk / Волгодонск
        821,  # Chechnya-Ingushetia / Чечено-Ингушетия
        826,  # Abkhazia / Абхазия
        827,  # Kabardino-Balkaria / Кабардино-Балкария
        828,  # North Ossetia / Северная Осетия
    ],
    'urals': [
        403,  # Tyumen / Тюмень
        571,  # Omsk / Омск
        572,  # Chelyabinsk / Челябинск
        573,  # Zlatoust / Златоуст
        580,  # Tobolsk / Тобольск
        582,  # Magnitogorsk / Магнитогорск
        653,  # Sverdlovsk / Свердловск
    ],
    'siberia': [
        40,  # Altai Krai / Алтайский край
        516,  # Dudinka / Дудинка
        562,  # Okhotsk / Охотск
        563,  # Chita / Чита
        564,  # Buryatia / Бурятия
        565,  # Bodaybo / Бодайбо
        566,  # Irkutsk / Иркутск
        567,  # Bratsk / Братск
        568,  # Krasnoyarsk / Красноярск
        569,  # Khakassia / Хакасия
        570,  # Novosibirsk / Новосибирск
        574,  # Yakutsk / Якутск
        575,  # Kirensk / Киренск
        576,  # Yeniseisk / Енисейск
        577,  # Surgut / Сургут
        578,  # Tomsk / Томск
        579,  # Salekhard / Салехард
        637,  # Kamchatka / Камчатка
        644,  # Kolyma / Колыма
        654,  # Oyrot Region / Ойратский регион
        822,  # Chukotka / Чукотка
        824,  # Yamalia / Ямал
        874,  # Magadan / Магадан
        875,  # Chukchi Peninsula / Чукотский полуостров
        876,  # Udachny / Удачный
        877,  # Verkhoyansk / Верхоянск
        878,  # Khatangsky / Хатангский район
    ],
    'steppe': [
        402,  # Akhtubinsk / Ахтубинск
        404,  # Kyzyl Orda / Кзыл-Орда
        405,  # Tashkent / Ташкент
        406,  # Guryev / Гурьев
        407,  # Ural'sk / Уральск
        583,  # Kostanay / Костанай
        584,  # Ashkhabad / Ашхабад
        585,  # Navoi / Навои
        586,  # Alma-Ata / Алма-Ата
        587,  # Ust Urt / Усть-Урт
        588,  # Semipalatinsk / Семипалатинск
        589,  # Ayaguz / Аягуз
        590,  # Akmolinsk / Акмолинск
        732,  # Pamir / Памир
        742,  # Stalinabad / Сталинабад
        823,  # Karakalpakstan / Каракалпакстан
        830,  # Bukhara / Бухара
        831,  # Khiva / Хива
        832,  # Tashauz / Дашогуз
        881,  # Karagandy / Караганда
        882,  # Pavlodar / Павлодар
    ],
    'far_east': [
        408,  # Vladivostok / Владивосток
        409,  # Khabarovsk / Хабаровск
        560,  # Nikolayevsk / Николаевск
        561,  # Amur / Амур
        655,  # North Sakhalin / Северный Сахалин
        657,  # Birobidzhan / Биробиджан
    ],
}

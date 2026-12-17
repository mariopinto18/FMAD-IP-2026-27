"""Catálogo de jogos para o projeto GameFinder.

Cada jogo é um dicionário e o catálogo é uma lista de dicionários.
Os preços são valores fictícios para fins educativos, não preços de mercado.
As avaliações são valores ilustrativos numa escala de 0 a 10.
"""

jogos = [
    {"id": 1,
     "titulo": 'Minecraft',
     "genero": 'Sandbox',
     "plataformas": ['PC', 'PlayStation', 'Xbox', 'Switch'],
     "ano": 2011,
     "preco": 29.99,
     "avaliacao": 9.2,
     "multiplayer": True,
     "horas": 100
     },

    {"id": 2,
     "titulo": 'Stardew Valley',
     "genero": 'Simulação',
     "plataformas": ['PC', 'PlayStation', 'Xbox', 'Switch'],
     "ano": 2016,
     "preco": 13.99,
     "avaliacao": 9.5,
     "multiplayer": True,
     "horas": 60
     },

    {"id": 3,
     "titulo": 'Hollow Knight',
     "genero": 'Aventura',
     "plataformas": ['PC', 'PlayStation', 'Xbox', 'Switch'],
     "ano": 2017,
     "preco": 14.99,
     "avaliacao": 9.4,
     "multiplayer": False,
     "horas": 30
     },

    {"id": 4,
     "titulo": 'Celeste',
     "genero": 'Plataformas',
     "plataformas": ['PC', 'PlayStation', 'Xbox', 'Switch'],
     "ano": 2018,
     "preco": 19.99,
     "avaliacao": 9.3,
     "multiplayer": False,
     "horas": 10
     },

    {"id": 5,
     "titulo": 'Portal 2',
     "genero": 'Puzzle',
     "plataformas": ['PC', 'Xbox'],
     "ano": 2011,
     "preco": 9.99,
     "avaliacao": 9.7,
     "multiplayer": True,
     "horas": 9
     },

    {"id": 6,
     "titulo": 'Terraria',
     "genero": 'Sandbox',
     "plataformas": ['PC', 'PlayStation', 'Xbox', 'Switch'],
     "ano": 2011,
     "preco": 9.99,
     "avaliacao": 9.1,
     "multiplayer": True,
     "horas": 80
     },

    {"id": 7,
     "titulo": 'Hades',
     "genero": 'Ação',
     "plataformas": ['PC', 'PlayStation', 'Xbox', 'Switch'],
     "ano": 2020,
     "preco": 24.99,
     "avaliacao": 9.6,
     "multiplayer": False,
     "horas": 25
     },

    {"id": 8,
     "titulo": 'Among Us',
     "genero": 'Estratégia',
     "plataformas": ['PC', 'PlayStation', 'Xbox', 'Switch'],
     "ano": 2018,
     "preco": 4.99,
     "avaliacao": 8.2,
     "multiplayer": True,
     "horas": 15
     },

    {"id": 9,
     "titulo": 'Overcooked! 2',
     "genero": 'Simulação',
     "plataformas": ['PC', 'PlayStation', 'Xbox', 'Switch'],
     "ano": 2018,
     "preco": 22.99,
     "avaliacao": 8.8,
     "multiplayer": True,
     "horas": 8
     },

    {"id": 10,
     "titulo": 'Cuphead',
     "genero": 'Plataformas',
     "plataformas": ['PC', 'PlayStation', 'Xbox', 'Switch'],
     "ano": 2017,
     "preco": 19.99,
     "avaliacao": 9.0,
     "multiplayer": True,
     "horas": 12
     },

    {"id": 11,
     "titulo": 'Slay the Spire',
     "genero": 'Estratégia',
     "plataformas": ['PC', 'PlayStation', 'Xbox', 'Switch'],
     "ano": 2019,
     "preco": 24.99,
     "avaliacao": 9.3,
     "multiplayer": False,
     "horas": 40
     },

    {"id": 12,
     "titulo": 'Ori and the Blind Forest',
     "genero": 'Plataformas',
     "plataformas": ['PC', 'Xbox', 'Switch'],
     "ano": 2015,
     "preco": 19.99,
     "avaliacao": 9.1,
     "multiplayer": False,
     "horas": 9
     },

    {"id": 13,
     "titulo": 'The Witcher 3',
     "genero": 'RPG',
     "plataformas": ['PC', 'PlayStation', 'Xbox', 'Switch'],
     "ano": 2015,
     "preco": 39.99,
     "avaliacao": 9.7,
     "multiplayer": False,
     "horas": 55
     },

    {"id": 14,
     "titulo": 'Undertale',
     "genero": 'RPG',
     "plataformas": ['PC', 'PlayStation', 'Xbox', 'Switch'],
     "ano": 2015,
     "preco": 9.99,
     "avaliacao": 9.4,
     "multiplayer": False,
     "horas": 7
     },

    {"id": 15,
     "titulo": 'Dead Cells',
     "genero": 'Ação',
     "plataformas": ['PC', 'PlayStation', 'Xbox', 'Switch'],
     "ano": 2018,
     "preco": 24.99,
     "avaliacao": 9.0,
     "multiplayer": False,
     "horas": 20
     },

    {"id": 16,
     "titulo": 'It Takes Two',
     "genero": 'Aventura',
     "plataformas": ['PC', 'PlayStation', 'Xbox', 'Switch'],
     "ano": 2021,
     "preco": 39.99,
     "avaliacao": 9.5,
     "multiplayer": True,
     "horas": 13
     },

    {"id": 17,
     "titulo": 'Rocket League',
     "genero": 'Desporto',
     "plataformas": ['PC', 'PlayStation', 'Xbox', 'Switch'],
     "ano": 2015,
     "preco": 0.0,
     "avaliacao": 8.9,
     "multiplayer": True,
     "horas": 35
     },

    {"id": 18,
     "titulo": 'Fall Guys',
     "genero": 'Plataformas',
     "plataformas": ['PC', 'PlayStation', 'Xbox', 'Switch'],
     "ano": 2020,
     "preco": 0.0,
     "avaliacao": 8.1,
     "multiplayer": True,
     "horas": 18
     },

    {"id": 19,
     "titulo": 'Civilization VI',
     "genero": 'Estratégia',
     "plataformas": ['PC', 'PlayStation', 'Xbox', 'Switch'],
     "ano": 2016,
     "preco": 29.99,
     "avaliacao": 8.8,
     "multiplayer": True,
     "horas": 90
     },

    {"id": 20,
     "titulo": 'Subnautica',
     "genero": 'Sobrevivência',
     "plataformas": ['PC', 'PlayStation', 'Xbox', 'Switch'],
     "ano": 2018,
     "preco": 29.99,
     "avaliacao": 9.2,
     "multiplayer": False,
     "horas": 30
     },
    {"id": 21,
     "titulo": 'The Legend of Zelda: Breath of the Wild',
     "genero": 'Aventura',
     "plataformas": ['Switch'],
     "ano": 2017,
     "preco": 59.99,
     "avaliacao": 9.8,
     "multiplayer": False,
     "horas": 50
     }, 
    {"id": 22,
     "titulo": 'Super Mario Odyssey',
     "genero": 'Plataformas',
     "plataformas": ['Switch'],
     "ano": 2017,
     "preco": 59.99,
     "avaliacao": 9.8,
     "multiplayer": False,
     "horas": 50
     }, 
    {"id": 23,
     "titulo": 'Animal Crossing: New Horizons',
     "genero": 'Simulação',
     "plataformas": ['Switch'],
     "ano": 2020,
     "preco": 59.99,
     "avaliacao": 9.5,
     "multiplayer": True,
     "horas": 100
    }  

]

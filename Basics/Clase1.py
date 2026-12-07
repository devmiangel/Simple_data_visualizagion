peliculas = {
    'peli_1': {
        'title': 'Interestelar',
        'duration': 2.75,
        'minutes': 169
    },
    'peli_2': {
        'title': 'Gran Turismo: La pelicula',
        'duration': 2.25,
        'minutes': 134
    },
    'peli_3': {
        'title': '2 Fast 2 Fourious',
        'duration': 1.8,
        'minutes': 107
    },
    'peli_4': {
        'title': 'Los juegos del hambre: Amanecer en la Cosecha',
        'duration': 2.5,
        'minutes': 150 
    },
    'peli_5': {
        'title': 'Narnia: El leon, la bruja y el ropero',
        'duration': 2.4,
        'minutes': 143
    },
    'peli_6': {
        'title': 'Gigantes de acero',
        'duration': 2.12,
        'minutes': 127
    },
    'peli_7': {
        'title': 'El señor de los anillor',
        'duration': 2.9,
        'minutes': 178 
    },
    'peli_8': {
        'title': 'Oppenheimer',
        'duration': 3,
        'minutes': 180
    },
    'peli_9': {
        'title': 'Troya',
        'duration': 2.7,
        'minutes': 196
    },
    'peli_10': {
        'title': 'Shrek',
        'duration': 1.5,
        'minutes': 90
    },

}

print(peliculas)

""" 
Pregunta Problema

cual es el promedio del tiempo en las peliculas que mas nos gustan para realizar una maraton de peliculas

"""
print('--------------------------------------------------------')
contuador_duracion = 0
contuador_minutos = 0

for pelicula in peliculas:
    contuador_duracion += peliculas[pelicula]['duration']
    contuador_minutos += peliculas[pelicula]['minutes']
    
    


print('--------------------------------------------------------')

print(contuador_duracion/10)
print(contuador_minutos/10)
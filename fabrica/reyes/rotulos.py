"""Rótulos de cada reel. Marcas: (desde, hasta, objeto, color, texto). Subtítulos: (desde, hasta, texto); con @ delante sale la web destacada."""
R, V, B = 'rojo', 'verde', 'blanco'
REELS = {
    'recetas': dict(cam='CÁMARA COCINA', hora='03:47', color=(255, 170, 40), web='recetasdeairfryer.com', tg='@recetasdeairfryer_es', gancho=('LA CÁMARA DE MI COCINA', 'LA NOCHE DE REYES'), hasta=3.3, cortes=(3.4, 5.6, 9.2, 11.8, 12.62, 13.6, 17.2, 20.3, 24.0, 27.2),
        marcas=[(1.5, 3.4, 'baltasar', V, 'REY MAGO 99 %'), (3.95, 5.6, 'plato', R, 'POLVORONES. OTRA VEZ'), (9.95, 11.8, 'tup', V, 'CROQUETAS 100 %'), (12.75, 13.6, 'cbaltasar', R, 'HAMBRE 97 %'), (18.3, 20.3, 'cmelchor', R, 'HIPNOTIZADO'), (25.75, 27.1, 'trio', V, 'FIGURAS DE BELÉN 100 %')],
        subs=[(.55, 1.12, '¡Chsss!'), (1.15, 3.35, 'Dejamos los regalos y nos vamos'), (3.75, 5.55, 'Otra vez polvorones…'), (5.75, 7.35, 'Dos mil años…'), (7.35, 9.15, 'comiendo polvorones'), (9.95, 11.7, 'Hay… croquetas'), (11.95, 12.6, '¿Cuántas?'), (12.75, 13.5, 'Todas.'), (13.95, 14.95, '200 grados'), (14.95, 15.9, '8 minutos'), (16.35, 17.0, 'Lo pone en'), (17.0, 20.25, '@'), (21.0, 24.0, '¿Mamá? ¡Hay alguien en la cocina!'), (24.25, 24.75, '¡Quietos!'), (24.75, 25.6, 'Somos el belén')],
        cta=('Mándaselo a quien hace', 'las mejores croquetas'), final=27.75),
    'brico': dict(cam='CÁMARA SALÓN', hora='04:12', color=(255, 190, 30), web='chollobrico.es', tg='@chollobrico_es', gancho=('LOS REYES MONTANDO', 'UNA BICI A LAS 4 AM'), hasta=3.5, cortes=(3.6, 9.3, 12.0, 14.9, 16.52, 17.55, 18.57, 21.8, 24.1),
        marcas=[(.15, 1.12, 'gaspar', R, 'RUIDO 104 dB'), (4.3, 7.5, 'ins', B, 'PASO 1 DE 487'), (12.6, 14.9, 'bici', V, 'BICI 99 %'), (17.7, 18.57, 'mont', R, 'SOBRAN 330'), (20.3, 21.8, 'bici', R, 'BICI 12 %'), (22.05, 24.1, 'rollo', V, 'SOLUCIÓN 100 %')],
        subs=[(1.2, 1.75, '¡Gaspar!'), (1.95, 2.85, '¡Que hay niños!'), (3.0, 3.55, 'Perdón'), (3.85, 4.8, 'Paso uno'), (5.4, 7.5, 'Pida ayuda a un adulto'), (7.75, 9.2, 'Tengo dos mil años'), (12.45, 14.6, 'Ha quedado… perfecta'), (15.15, 16.4, 'Sobran tornillos'), (16.65, 17.4, '¿Cuántos?'), (17.75, 18.5, 'Todos'), (22.05, 23.4, 'Cinta americana'), (24.35, 26.3, 'La próxima, taladro nuevo')],
        cta=('Mándaselo a quien esta', 'noche le toca montar'), final=26.4),
    'voltio': dict(cam='CÁMARA ELECTROLINERA', hora='05:20', color=(70, 235, 130), web='chollovoltio.es', tg='@CholloVoltio', gancho=('LOS REYES TAMBIÉN', 'BUSCAN ENCHUFE'), hasta=3.2, cortes=(3.3, 6.15, 7.8, 11.6, 15.2, 17.2, 19.75, 21.5),
        marcas=[(.9, 3.3, 'cam', V, 'CAMELLO 99 %'), (8.0, 9.4, 'poste', R, 'LENTO 3,7 kW'), (12.7, 15.2, 'trineo', V, 'TRINEO AL 100 %'), (15.5, 17.2, 'cnoel', R, 'DORMIDO 100 %'), (20.35, 21.5, 'cam', R, 'LO HA OÍDO')],
        bateria=[(.5, 3.3, 3), (19.9, 21.5, 4)],
        subs=[(3.55, 4.75, '¿Cuánto le queda?'), (5.0, 6.1, 'Ocho horas'), (6.35, 7.75, '¿OCHO HORAS?'), (7.95, 9.3, 'Es que es el lento'), (9.55, 10.55, '¿Y el rápido?'), (10.75, 11.55, 'Ocupado'), (12.55, 13.7, 'Papá Noel'), (13.95, 15.2, 'Al cien por cien'), (15.55, 17.0, 'Y durmiendo'), (17.35, 18.3, 'Os lo dije'), (18.45, 19.7, 'El de gasolina'), (21.7, 23.05, 'Ponte un cargador en casa')],
        cta=('Mándaselo a quien deja', 'el coche lleno enchufado'), final=23.1),
}

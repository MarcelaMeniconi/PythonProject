import logging

def create_logger(nombre, archivo, nivel=logging.INFO):
    """
    Metodo que permite administrar de forma independiente la generacion de logs empleando el modulo logging.
    """
    logger = logging.getLogger(nombre)
    logger.setLevel(nivel)
    
    if not logger.hasHandlers():
        handler = logging.FileHandler(archivo, mode='a')
        
        formatter = logging.Formatter('%(asctime)s - %(message)s', datefmt='%Y-%m-%d %H:%M:%S')
        
        handler.setFormatter(formatter)
        logger.addHandler(handler)
    
    return logger
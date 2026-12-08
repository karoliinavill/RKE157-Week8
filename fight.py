import random


def calculate_hit(name, weapon):
    '''
    Arvutab löögijõu, võttes arvesse nime pikkust ja relva nime pikkust.
    Args:
        name: str - kangelase või kurikaela nimi
        weapon: str - relva nimi
    Returns:
        int - löögijõud
    '''
    base = len(name)
    bonus = random.randint(0, len(weapon))

    return base + bonus
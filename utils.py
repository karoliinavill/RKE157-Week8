def clean_my_list(some_list):
    '''
    Puhastab antud nimekirja, eemaldades iga elemendi algusest ja lõpust tühikud ja reaahetused ning tagastab uue nimekirja.
    Args:
        some_list: list - nimekiri, mida puhastada
    Returns:
        list - puhastatud nimekiri
    '''
    
    clean_list = []

    for element in some_list:
        clean_element = element.strip()
        clean_list.append(clean_element)
    
    return(clean_list)
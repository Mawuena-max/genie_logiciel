# Métrique disque occupé
# On réalise une matrice où les 0 seront des cases rouges, les 1 des cases noires et les 2 des cases blanches.

import numpy as np
import colorsys
#import unicornhathd



def c(disque_oc):
    '''
    >>> matrix=c("disque_oc")
    >>> print(matrix[0])
    [2. 2. 2. 2. 2. 2. 2. 1. 1. 2. 2. 2. 2. 2. 2. 2.]
    '''

    matrix=np.zeros([16, 16])


    matrix[0] = [2,2,2,2,2,2,2,1,1,2,2,2,2,2,2,2] #Ligne1
    matrix[1] = [2,2,2,2,2,1,1,0,0,1,1,2,2,2,2,2] #Ligne2
    matrix[2] = [2,2,2,1,1,0,0,0,0,0,0,1,1,2,2,2] #Ligne3
    matrix[3] = [2,2,1,0,0,0,0,0,0,0,0,0,0,1,2,2] #Ligne4
    matrix[4] = [2,2,1,0,0,0,0,0,0,0,0,0,0,1,2,2] #Ligne5
    matrix[5] = [2,1,0,0,0,0,0,0,0,0,0,0,0,0,1,2] #Ligne6
    matrix[6] = [2,1,0,0,0,0,0,0,0,0,0,0,0,0,1,2] #Ligne7
    matrix[7] = [1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1] #Ligne8
    matrix[8] = [1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1] #Ligne9
    matrix[9] = [2,1,0,0,0,0,0,0,0,0,0,0,0,0,1,2] #Ligne10
    matrix[10] = [2,1,0,0,0,0,0,0,0,0,0,0,0,0,1,2] #Ligne11
    matrix[11] = [2,2,1,0,0,0,0,0,0,0,0,0,0,1,2,2] #Ligne12
    matrix[12] = [2,2,1,0,0,0,0,0,0,0,0,0,0,1,2,2] #Ligne13
    matrix[13] = [2,2,2,1,1,0,0,0,0,0,0,1,1,2,2,2] #Ligne14
    matrix[14] = [2,2,2,2,2,1,1,0,0,1,1,2,2,2,2,2] #Ligne15
    matrix[15] = [2,2,2,2,2,2,2,1,1,2,2,2,2,2,2,2] #Ligne16

        


        #

    return matrix





if __name__=="__main__":
    import doctest
    doctest.testmod()

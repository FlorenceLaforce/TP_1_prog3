import random
import matplotlib.pyplot as plt

class CroissancePlante:
    def __init__(self):
        self.__temps = [] #liste
        self.__hauteurs = [] #liste

    #getter de temps
    @property
    def temps(self):
        return self.__temps.copy()
    #getter de hauteur
    @property
    def hauteurs(self):
        return self.__hauteurs.copy()

    def ajouter_mesure(self, t: float, h: float):
        # vérifie si t et h sont des nombres et des float (numérique)
        if not isinstance(t, (int, float)) or not isinstance(h, (int, float)):
        # si non, on raise une erreur
            raise TypeError("Le temps et la hauteur doivent être un chiffre.")
        # regarde si t est plus petit que 0
        if t < 0:
            #si oui, on raise une erreur
            raise ValueError("Le temps doit être >= 0.")

        # on regarde si le temps est décroissant
        if self.__temps and t <= self.__temps[-1]:
            raise ValueError("Le temps doit être strictement croissant.")

        self.__temps.append(float(t))
        self.__hauteurs.append(float(h))

        if len(self.__temps) != len(self.__hauteurs):
            raise ValueError("le temps doit etre egal a la hauteur")

    def imposer_croissance_temps(self):
        #boucle qui regarde la longeur du temps
        for i in range(1, len(self.__temps)):

            if self.__temps[i] <= self.__temps[i - 1]:
                raise ValueError("Les temps doivent être strictement croissants.")
        return True

    def tracer(self):
        if (len(self.__temps) or len(self.__hauteurs)) == 0:
            raise ValueError("Aucune donnée disponible pour tracer le graphique.(listes vides)")

        if len(self.__temps) != len(self.__hauteurs):
            raise ValueError("Les listes ne sont pas de la même longueur")

        plt.figure(figsize=(8, 5))
        plt.plot(self.__temps, self.__hauteurs,marker="s",color="green",linestyle="-.")
        plt.title("Croissance de la plante")
        plt.xlabel("Temps (jours)")
        plt.ylabel("Hauteur (cm)")
        plt.grid(True, linestyle="--")
        plt.show()


plante = CroissancePlante()
plante.ajouter_mesure(0, 5)
plante.ajouter_mesure(2, 10)
plante.ajouter_mesure(4, 18)
plante.ajouter_mesure(6, 25)

print("Temps mesurés :", plante.temps)
print("Hauteurs mesurées :", plante.hauteurs)

plante.tracer()



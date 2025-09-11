import random
import matplotlib.pyplot as plt

# Exercice fait en classe
class Montecarlo:

    def __init__(self, nb_points=10000):
        self.x_in = []
        self.y_in = []
        self.x_out = []
        self.y_out = []
        self.nb_points = nb_points

    def generer_points(self):
        # Boucle afin de générer des point x et y entre -1 et 1
        for i in range(self.nb_points):
            x = random.uniform(-1, 1) #aléatoire
            y = random.uniform(-1, 1) #aléatoire
            if x ** 2 + y ** 2 <= 1: #vérifie si c'est bien un cercle ( 1 et -1)
                self.x_in.append(x) #si x est bon, on lajoute a la liste x_in
                self.y_in.append(y) #si y est bon, on l'ajoute a la liste y_in
            else:
                self.x_out.append(x) #si x mauvais, on le met dans la liste x_out
                self.y_out.append(y) #si y mauvais, on l'ajoujoute a la list y_out

    def estimer_pi(self):
        if self.nb_points == 0: #si il y a aucun point on return 0
            return 0
        else:
            return 4 * len(self.x_in) / self.nb_points


    #def afficher_nb_points(self):
    #   toute_les_X = self.x_in + self.x_out
    #   plt.hist(toute_les_X)
    #   plt.title("Distribution des abscisses des points")
    #   plt.xlabel("Valeurs de x")
    #   plt.ylabel("Fréquence")
    #   plt.show()

    # méthode permetant d'afficher le graphique
    def afficher_nb_points(self):
        plt.xlim(-1,1)
        plt.ylim(-1,1)

        plt.scatter(self.x_in, self.y_in, color='b', s=1)
        plt.scatter(self.x_out, self.y_out, color='r', s=1)

        plt.show()
        plt.figure(figsize=(6,6))
        #for i in (self.x_in, self.y_in):
        #    plt.plot(i[0], i[1], '.g')
        #for i in (self.x_out, self.y_out):
        #    plt.plot(i[0], i[1], '.r')



mc = Montecarlo(nb_points=10000)
mc.generer_points()
pi = mc.estimer_pi()

print(f"Estimation de pi est : {pi:.6f}")
mc.afficher_nb_points()

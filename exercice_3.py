class Documents:
    def __init__(self, id: str, titre: str, annee: int, dispo: bool):
        self.__id = id
        self.__titre = None
        self.__annee = None
        self.__dispo = True

        self.titre = titre
        self.annee = annee

    def get_id(self):
        return self.__id

    def get_titre(self):
        return self.__titre

    @get_titre.setter
    def titre(self, value: str):
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Le titre doit être une chaîne non vide.")
        self.__titre = value.strip()

    def get_annee(self):
        return self.__annee

    @get_annee.setter
    def annee(self, value: int):
        if not isinstance(value, int) or value <= 0:
            raise ValueError("L'année doit être un entier positif.")
        self.__annee = value

    def get_dispo(self):
        return self.__dispo

    def emprunter(self):
        if not self.__dispo:
            raise RuntimeError("Le document est déjà emprunté.")
        self.__dispo = False

    def rendre(self):
        if self.__dispo:
            raise RuntimeError("Le document est déjà disponible.")
        self.__dispo = True

    def __str__(self):
        etat = "Disponible" if self.__dispo else "Emprunté"
        return f"[{self.__id}] {self.__titre} ({self.__annee}) - {etat}"

class Livre(Documents):
    def __init__(self, id: str, titre: str, annee: int, dispo: bool, auteur: str, nb_pages: int):
        super.__init__(id, titre, annee)
        self.__auteur = None
        self.__nb_pages = None

    @property
    def get_auteur(self):
        return self.__auteur

    @get_auteur.setter
    def auteur(self, value: str):
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Le titre doit être une chaîne non vide.")
        self.__titre = value.strip()

    @property
    def get_nb_pages(self):
        return self.__nb_pages

    @get_nb_pages.setter
    def nb_pages(self, value: int):
        if not isinstance(value, int) or value < 0:
            raise ValueError("Le nombres de page doit être un chiffre et plus grand que 0.")
        self.__nb_pages = value

    def __str__(self):
        return super().__str__() + f" | Livre de {self.__auteur}, {self.__nb_pages} pages"

class Magazine(Documents):
    def __init__(self, id: str, titre: str, annee: int, dispo: bool, numero: int):
        super.__init__(id, titre, annee)
        self.__numero = None
        self.numero = numero

    @property
    def get_numero(self):
        return self.__numero

    @get_numero.setter
    def numero(self, value: int):
        if not isinstance(value, int) or value < 0:
            raise ValueError("Le numéro du magazine doit être un entier positif.(plus grand que 0)")
        self.__numero = value

    def __str__(self):
        return super().__str__() + f" | Magazine de {self.__numero}"

class DVD(Documents):
    def __init__(self, id: str, titre: str, annee: int, dispo: bool, durer_min: int):
        super.__init__(id, titre, annee)
        self.__durer_min = None
        self.durer_min = durer_min

    @property
    def duree_min(self):
        return self.__duree_min

    @duree_min.setter
    def duree_min(self, value: int):
        if not isinstance(value, int) or value <= 0:
            raise ValueError("La durée doit être > 0 minutes.")
        self.__duree_min = value

    def __str__(self):
        return super().__str__() + f" | DVD ({self.__duree_min} min)"







class Documents:
    def __init__(self, id: str, titre: str, annee: int, dispo: bool):
        self.__id = id
        self.__titre = None
        self.__annee = None
        self.__dispo = True

        self.titre = titre
        self.annee = annee

    @property
    def get_id(self):
        return self.__id

    #@get_id.setter
    #def get_id(self, value: str):
    #    if not isinstance(value, str) or not value.strip():
    #        raise ValueError("ID non valide")
    #    self.__id = value


    @property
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

class Adherent:
    def __init__(self, id: str, nom: str, emprunts: list, journal: list):
        self.__id = id
        self.__nom = nom
        self.__emprunts = []
        self.__journal = []

    @property
    def get_id(self):
        return self.__id

    #@get_id.setter
    #def get_id(self, value: str):
    #    if not isinstance(value, str) or not value.strip():
    #        raise ValueError("ID non valide")
    #    self.__id = value

    @property
    def get_nom(self):
        return self.__nom

    @get_nom.setter
    def get_nom(self, value: str):
        if not isinstance(value, str) or not value.strip():
            raise ValueError("NOM non valide")
        self.__nom = value.strip()

    def get_emprunts(self):
        return self.__emprunts.copy()

    def get_journal(self):
        return self.__journal.copy()

    def limite_emprunt(self) -> int:
        return 3

    def emprunter(self, doc: Documents) -> None:
        if len(self.__emprunts) >= self.limite_emprunt():
            raise ValueError(f"Le nombre d'emprunt de {self.__nom} est déja à sa limite de {self.limite_emprunt()}")

        if not doc.get_dispo():
            raise ValueError(f"Le document {doc.titre} n'est pas disponible")

        if isinstance(doc, Magazine):
            for d in self.__emprunts:
                if isinstance(d, Magazine):
                    raise ValueError("Vous ne pouvez pas emprunter plus d'un magazine a la fois")

            doc.emprunter()
            self.__emprunts.append(doc)
            self.__journal.append(f"Emprunt fait:{doc.titre}")

    def rendre(self, doc: Documents) -> None:
        if doc not in self.__emprunts:
            raise ValueError(f"{self.__nom} n’a pas emprunté '{doc.titre}'.")

        doc.rendre()
        self.__emprunts.remove(doc)
        self.__journal.append(f"Retour : {doc.titre}")


    def __str__(self):
        return f"Adhérent {self.__id} & {self.__nom} | Emprunts : {len(self.__emprunts)}"


class AdherentPremium(Adherent):
    def limite_emprunt(self) -> int:
        return 5

#regarder ca
class Bibliotheque:
    def __init__(self):
        self.__documents = []

    # Getter
    @property
    def documents(self):
        return self.__documents.copy()

    # Ajouter un document au catalogue
    def ajouter_document(self, doc: Documents) -> None:
        if not isinstance(doc, Documents):
            raise TypeError("Seuls des objets de type Document peuvent être ajoutés au catalogue.")
        self.__documents.append(doc)

    # Recherche insensible à la casse par mot-clé dans le titre
    def rechercher_par_titre(self, mot: str) -> list[Documents]:
        mot = mot.lower().strip()
        return [doc for doc in self.__documents if mot in doc.titre.lower()]




livre1 = Livre("1", "The summer i turned pretty", 2021, True, "bob", 500)
livre2 = Livre("2", "Hatchi", 2003, False, "karla", 1000)
magazine1 = Magazine("M1", "PlayBoy", 2001, True,105 )






from dataclasses import dataclass

# PONTE TRA DAO E MODEL
@dataclass
class Rotta:
    id: int
    id_magazzino1 : int
    id_magazzino2 : int
    distanza : float
    tipo_strada : str
    durata : int
    anno: int

    @property
    def fattore_strada(self):
        if self.tipo_strada == 'autostrada':
            return 1
        elif self.tipo_strada == 'statale':
            return 1.5
        else:
            return 2





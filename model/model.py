import networkx as nx
from database.dao import DAO
import copy

class Model:
    def __init__(self):
        """Definire le strutture dati utili"""
        # TODO
        self.G = nx.Graph()
        self.id_map = {}
        magazzini = DAO.get_magazzini()
        if magazzini is None:
            print('ERRORE')
        else:
            for m in magazzini:
                self.id_map[m.id] = m



    def build_weighted_graph(self, year: int):
        """
        Costruisce il grafo pesato dei magazzini considerando solo le rotte con campo `anno` <= year passato
        come argomento.
        Il peso del grafo è dato dal prodotto "distanza * fattore_strada"
        """
        # TODO
        self.G.clear()
        rotte = DAO.get_rotte_filtrate(year)
        if rotte is not None:
            for r in rotte:
                if r.id_magazzino1 in self.id_map and r.id_magazzino2 in self.id_map:
                    m1 = self.id_map[r.id_magazzino1]
                    m2 = self.id_map[r.id_magazzino2]
                    weight = float(r.distanza)*r.fattore_strada
                    self.G.add_edge(m1,m2,weight=weight)


    def get_edges_weight_min_max(self):
        """
        Restituisce min e max peso degli archi nel grafo
        :return: il peso minimo degli archi nel grafo
        :return: il peso massimo degli archi nel grafo
        """
        # TODO
        if self.G.number_of_edges() == 0:
            return None,None
        else:
            l_pesi=[]
            for m1,m2,attr in self.G.edges(data=True):
                l_pesi.append(attr['weight'])
            return min(l_pesi),max(l_pesi)





    def count_edges_by_threshold(self, soglia):
        """
        Conta il numero di archi con peso < soglia e > soglia
        :param soglia: soglia da considerare nel conteggio degli archi
        :return minori: archi con peso < soglia
        :return maggiori: archi con peso > soglia
        """
        # TODO
        c_sopra_soglia = 0
        c_sotto_soglia = 0
        for m1, m2, attr in self.G.edges(data=True):
            if attr['weight'] < soglia:
                c_sotto_soglia+=1
            elif attr['weight'] > soglia:
                c_sopra_soglia+=1
        return c_sotto_soglia, c_sopra_soglia

    def get_nodes(self):
        return len(self.G.nodes)

    def get_edges(self):
        return  len(self.G.edges)


    """Implementare la parte di ricerca del cammino minimo"""
    # TODO
    def cammino_minimo_nx(self,soglia):
        # grafo temporaneo
        g = nx.Graph()
        for m1, m2, attr in self.G.edges(data=True):
            # con peso maggiore della soglia
            if attr['weight']>soglia:
                g.add_edge(m1,m2,weight=attr['weight'])
        # se non ci sono almeno 2 archi e 3 nodi
        # il cammino non va bene, inutile cercare
        if len(g.edges)<2 or len(g.nodes)<3:
            return []
        # variabili per salvare il risultato finale
        l_percorso_migliore = []
        peso_tot_migliore = float('inf') # infinito così il primo percorso valido vince subito
        # per ogni magazzino tra tutti i nodi (no partenza fissa)
        for m in g.nodes():
            # dijkstra calcola i cammini minimi da m verso tutti gli altri nodi
            # restituisce due dizionario che hanno come chiave il nodo di arrivo
            # distanze è una somma di pesi che arrivano fino all'arrivo
            # percorsi è una lista ordinata di nodi fino all'arrivo
            distanze, percorsi = nx.single_source_dijkstra(g,m,weight ='weight')
            # controllo ogni cammino
            for destinazione,percorso in percorsi.items():
                # scarto i percorsi con meno di 3 nodi
                # tengo il percorso solo se batte il 'record' corrente
                if len(percorso)>=3 and distanze[destinazione]<peso_tot_migliore:
                    peso_tot_migliore = distanze[destinazione]
                    l_percorso_migliore = percorso
        return l_percorso_migliore

    def cammino_minimo_ricorsione(self,soglia):
        # record
        self._pesoMigliore = float("inf")
        self._soluzioneMigliore = []
        # proviamo ogni magazzino dal grafo principale come punto di partenza
        for m in self.G.nodes():
            # il percorso parziale è una lista (di m)
            parziale = [m]
            self.ricorsione(parziale,0,soglia)

        return self._soluzioneMigliore




    def ricorsione(self,parziale,peso_accumulato,soglia):
        # se battiamo il record, mi fermo subito
        if peso_accumulato>=self._pesoMigliore:
            return
        # sennò
        else:
            # se la lunghezza del percorso parziale è maggiore di 3
            if len(parziale)>=3:
                # certezza di aver battuto il record
                # la soluzione è valida
                self._pesoMigliore = peso_accumulato
                self._soluzioneMigliore = copy.deepcopy(parziale)
                return
        # esplorazione dei nodi vicini a parziale[-1] (ultimo nodo aggiunto della soluzione parziale)
        for vicino in self.G.neighbors(parziale[-1]):
            # leggiamo il suo peso
            peso_arco = self.G[parziale[-1]][vicino]["weight"]
            # vincolo l'esplorazione a nodi non ancora visitati e il peso dell'arco deve essere maggiore della soglia
            if vicino not in parziale and peso_arco>soglia:
                # provo ad aggiungere il nodo vicino
                parziale.append(vicino)
                # ricorro
                self.ricorsione(parziale,peso_accumulato+peso_arco,soglia)
                # backtracking : tolgo il vicino per provare il prossimo
                parziale.pop()
















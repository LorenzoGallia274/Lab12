import flet as ft
from UI.view import View
from model.model import Model


class Controller:
    def __init__(self, view: View, model: Model):
        self._view = view
        self._model = model

    def handle_grafo(self, e):
        """Callback per il pulsante 'Crea Grafo'."""
        if getattr(self._model, "G", None) is None:
            return

        try:
            anno = int(self._view.txt_anno.value)
        except ValueError:
            self._view.show_alert("Inserisci un numero valido per l'anno.")
            return
        if anno < 1950 or anno > 2024:
            self._view.show_alert("Anno fuori intervallo (1950-2024).")
            return

        self._model.build_weighted_graph(anno)
        self._view.lista_visualizzazione_1.controls.clear()
        self._view.lista_visualizzazione_1.controls.append(
            ft.Text(f"Grafo calcolato: {self._model.G.number_of_nodes()} nodi, {self._model.G.number_of_edges()} archi")
        )
        min_p, max_p = self._model.get_edges_weight_min_max()
        if min_p is None:
            self._view.lista_visualizzazione_1.controls.append(ft.Text("Nessuna rotta fino all'anno indicato."))
        else:
            self._view.lista_visualizzazione_1.controls.append(ft.Text(f"Peso min: {min_p:.2f}, Peso max: {max_p:.2f}"))
        self._view.page.update()

    def handle_conta_archi(self, e):
        """Callback per il pulsante 'Conta Archi'."""
        if getattr(self._model, "G", None) is None:
            return

        try:
            soglia = float(self._view.txt_soglia.value)
        except ValueError:
            self._view.show_alert("Inserisci un numero valido per la soglia.")
            return

        min_p, max_p = self._model.get_edges_weight_min_max()
        if min_p is None:
            self._view.show_alert("Crea prima il grafo.")
            return
        if soglia < min_p or soglia > max_p:
            self._view.show_alert(f"Soglia fuori range ({min_p:.2f}-{max_p:.2f})")
            return

        minori, maggiori = self._model.count_edges_by_threshold(soglia)
        self._view.lista_visualizzazione_2.controls.clear()
        self._view.lista_visualizzazione_2.controls.append(ft.Text(f"Archi < {soglia}: {minori}, Archi > {soglia}: {maggiori}"))
        self._view.page.update()

    """Implementare la parte di ricerca del cammino minimo"""
    # TODO
    def handle_cammino_minimo(self,e):
        # controllo di sicurezza: verifico che il grafo esista nel model
        if getattr(self._model, "G", None) is None:
            return
        # eccez.
        try:
            # leggo la soglia nell'interfaccia e verifico che sia un numero valido
            soglia = float(self._view.txt_soglia.value)
        except ValueError:
            self._view.show_alert("Inserisci un numero valido per la soglia.")
            return

        min_p, max_p = self._model.get_edges_weight_min_max()
        if min_p is None:
            # verifico che il grafo isa stato prima creato
            self._view.show_alert("Crea prima il grafo.")
            return
        # se la soglia è fuori dal range di peso
        if soglia < min_p or soglia > max_p:
            self._view.show_alert(f"Soglia fuori range ({min_p:.2f}-{max_p:.2f})")
            return
        # pulisco i risultsti della ricerca precedente
        self._view.lista_visualizzazione_3.controls.clear()
        # chiedo il cammino minimo al model con la prima tecnica
        percorso = self._model.cammino_minimo_nx(soglia)
        # se la lunghezza del cammino è zero
        if len(percorso)==0:
            # inserisco un messaggio che avvisa l'utente
            self._view.lista_visualizzazione_3.controls.append(ft.Text('NO cammino valido per soglia inserita'))
            self._view.page.update()
            return
        # per ogni arco (tramite nodi-1)
        for i in range(0,len(percorso)-1):
            nodo_partenza = percorso[i]
            nodo_arrivo = percorso[i+1]
            # recupero il peso
            peso = self._model.G[nodo_partenza][nodo_arrivo]['weight']
            # aggiungo la riga formattata nella view
            self._view.lista_visualizzazione_3.controls.append(ft.Text(f'{nodo_partenza} --> {nodo_arrivo} [peso: {peso:.2f}]'))

        self._view.page.update()





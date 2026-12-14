from database.DB_connect import DBConnect
from model.rotta import Rotta
from model.magazzino import Magazzino

class DAO:
    """
    Implementare tutte le funzioni necessarie a interrogare il database.
    """
    # TODO
    @staticmethod
    def get_magazzini():
        cnx = DBConnect.get_connection()
        result = []

        if cnx is None:
            print("❌ Errore di connessione al database.")
            return None

        cursor = cnx.cursor(dictionary=True)
        query = (""" select *
                     from magazzino
            """)
        try:
            cursor.execute(query)
            for row in cursor:
                magazzino = Magazzino(**row)
                result.append(magazzino)
        except Exception as e:
            print(f"Errore durante la query get_magazzini: {e}")
            result = None
        finally:
            cursor.close()
            cnx.close()

        return result

    @staticmethod
    def get_rotte_filtrate(anno):
        cnx = DBConnect.get_connection()
        result = []

        if cnx is None:
            print("❌ Errore di connessione al database.")
            return None

        cursor = cnx.cursor(dictionary=True)
        query = (""" select *
                     from rotta 
                     where anno<=%s

         """)
        try:
            cursor.execute(query, (anno,))
            for row in cursor:
                rotta = Rotta(**row)
                result.append(rotta)
        except Exception as e:
            print(f"Errore durante la query get_rotte_filtrate: {e}")
            result = None
        finally:
            cursor.close()
            cnx.close()

        return result


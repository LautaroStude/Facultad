package aed.tp2;
import java.util.ArrayList;


public class Trie<T> {
    private NodoTrie raiz;

    public class NodoTrie {
        ArrayList<NodoTrie> hijos;
        T valor;
        

        public NodoTrie() {
            
        hijos = new ArrayList<>(256); // array de 256 posiciones para cubrir caracteres ASCII
            for (int i = 0; i < 256; i++) {
                hijos.add(null);}
            valor = null;
        }
    }
    public Trie() {
        this.raiz = new NodoTrie();
    }

    public void insertar(String nombre, T p) {
        NodoTrie actual = raiz;
        
        for (int i = 0; i < nombre.length(); i++) {
            char letra = nombre.charAt(i);
            
            if (actual.hijos.get(letra) == null) {
                actual.hijos.set(letra, new NodoTrie());
            }
            actual = actual.hijos.get(letra);
        }
        
        actual.valor = p;
    }


    public T buscar(String nombre) {
        NodoTrie actual = raiz;
        
        for (int i = 0; i < nombre.length(); i++) {
            char letra = nombre.charAt(i);
            
            if (actual.hijos.get(letra) == null) {
                return null; // El camino no existe
            }
            actual = actual.hijos.get(letra);
        }
        
        return actual.valor;
    }

}

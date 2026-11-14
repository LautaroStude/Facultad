package aed.tp2;

import java.util.ArrayList;

public class ABB<T extends Comparable<T>> {
    private Nodo _raiz;
    public  int _cardinal;


    public  class Nodo {
        Nodo izq;
        Nodo der;
        Nodo padre;
        T valor;
        

        private Nodo(T dato){
            valor = dato;
            izq = null;
            der = null;
            padre = null;

        }

        
    }

    public ABB() {
        _raiz = null;
        _cardinal = 0;

    }

    public void insertar(T elem){
        if(pertenece(elem)){return;}
        Nodo nodoAInsertar = new Nodo(elem);

        if(_cardinal == 0){
            _raiz = nodoAInsertar;
            this._cardinal++;
            return;
        }
        
        Nodo ultimoBuscado = buscarNodo(elem);
        nodoAInsertar.padre = ultimoBuscado;

        if(ultimoBuscado.valor.compareTo(elem) > 0){
                ultimoBuscado.izq = nodoAInsertar;
                
        }else{
                ultimoBuscado.der = nodoAInsertar;
                
            }

        _cardinal++;
        
    }
    public int cardinal(){
        return _cardinal;
    }

    public boolean pertenece(T elem){
        Nodo n = buscarNodo(elem);
        return n != null && n.valor.compareTo(elem) == 0;
    }

    public  Nodo buscarNodo(T elem){

        Nodo actual = _raiz;
        Nodo ultimo = null;
        while (actual != null) {
            ultimo = actual;
            int cmp = actual.valor.compareTo(elem);

            if (cmp == 0){
                return actual;
            }
            if(cmp > 0){
                actual = actual.izq;
            }else{
                    actual = actual.der;
                } 
        }
        return ultimo;

  
    }

    public ArrayList<T> iteradorInOrder(){
        ArrayList<T> res = new ArrayList<T>(_cardinal);

        inOrder(_raiz,res);

        return res;
    }

    private void inOrder(Nodo actual, ArrayList<T> lista){
        if(actual != null){
            inOrder(actual.izq, lista);
            lista.add(actual.valor);
            inOrder(actual.der, lista);
        }
    }


}

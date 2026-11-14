package aed.tp2;
import java.util.ArrayList;
import java.util.Comparator;

public class Heap<T> {
    private ArrayList<NodoHeap> miArray;
    private int longitud;
    private Comparator<T> cmp;
    

    public Heap(Comparator<T> cmp){
        miArray = new ArrayList<>();
        this.longitud = 0;
        this.cmp = cmp;
    }

    private boolean mayor(int i, int j) {
        return cmp.compare(miArray.get(i).valor, miArray.get(j).valor) > 0;
    }

public T desencolar(){
    if (longitud == 0){return null;}
    NodoHeap desencolado = miArray.get(0);
    NodoHeap ultimoElemento = miArray.remove(longitud-1);
    longitud--;
    if(longitud > 0){
        miArray.set(0, ultimoElemento);
        ultimoElemento.indice = 0; 
        actualizarPos(0);
    }

    return desencolado.valor;
}

public  NodoHeap encolar(T user){
    NodoHeap nodoAEncolar = new NodoHeap(user, longitud);
    miArray.add(nodoAEncolar);
    longitud++;
    actualizarPos(longitud-1);
    
    return nodoAEncolar;

}

private void actualizarPos(int i) {
        int padre = (i - 1) / 2;
        if (i > 0 && mayor(i, padre)) {
            swapArriba(i);
        } else {
            swapAbajo(i);
        }
    }

private void swapArriba(int i) {
        boolean encontre = false;
        while (i > 0 && !encontre) {
            int padre = (i - 1) / 2;
            if (mayor(i, padre)) {
                swap(i, padre);
                i = padre;
            } else {
                encontre = true;
            }
        }
    }

private void swapAbajo(int i){
    boolean encontre = false;
    while ((2*i + 1) < longitud && encontre == false) {
        int hijoIzq = 2 * i + 1;
        int hijoDer = 2 * i + 2;
        int hijoMayor = hijoIzq;

        if(hijoDer < longitud && mayor(hijoDer, hijoIzq)){
            hijoMayor = hijoDer;
        }

        if(mayor(hijoMayor, i)){
            swap(i, hijoMayor);
            i = hijoMayor;
        }else{
            encontre = true;
        }
        
    }
}

private void swap(int i, int j) {
        NodoHeap temp1 = miArray.get(i);
        NodoHeap temp2 = miArray.get(j);
        miArray.set(i, temp2);
        miArray.set(j, temp1);
        miArray.get(i).indice = i;
        miArray.get(j).indice = j;
    }

    private  class NodoHeap implements Handle<T> {
        private T valor;
        private int indice;

        public NodoHeap(T pasado, int indice){
            valor = pasado;
            this.indice = indice;
        }

        @Override
        public void eliminar() {
            return ;
            
        }

        @Override
        public T valor() {
            return this.valor;
        }

        @Override
        public void modificar(T v) {
            this.valor = v;
            // v.handleDelHeap = this;
            actualizarPos(indice);

        }

        @Override
        public boolean equals(Handle<T> h) {
            return (h.valor() == this.valor);
        }
        
    }


}



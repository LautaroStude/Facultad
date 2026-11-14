package aed.tp2;

import java.util.Comparator;

public class Usuario implements Comparable<Usuario> {
    private int id;
    public double millasDisponibles;
    public double millasAcumuladas;
    public double millasCanjeadas;
    public Handle<Usuario> handleDelHeap;
    public boolean tieneDestinoUnico;
    public Usuario destinoUnico;

    public Usuario(int iden){
        this.id = iden;
        this.millasDisponibles = 0;
        this.millasAcumuladas = 0;
        this.millasCanjeadas = 0;
        this.tieneDestinoUnico = true; 
        this.handleDelHeap =  null;
        this.destinoUnico = null;
    }

    public int id(){
        return id;
    }

    public double factorCat(){
        double res;
        if(millasAcumuladas < 10000){
            res = 1;
        }
        else if((millasAcumuladas >= 10000) & (millasAcumuladas < 50000)){
            res = 1.5;
        }
        else if((millasAcumuladas >= 50000) & (millasAcumuladas < 1000000)){
            res = 2;
        }else{res = 0;}

        return res;
    }

    @Override
    public int compareTo(Usuario otro) {
        return Integer.compare(this.id, otro.id);
    }

    public class comparadorPorMillas implements Comparator<Usuario>{
        @Override
        public int compare(Usuario a, Usuario b){
            return Double.compare(a.millasDisponibles,b.millasDisponibles);
        }

    }


}




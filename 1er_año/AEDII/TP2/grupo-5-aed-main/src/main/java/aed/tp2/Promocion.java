package aed.tp2;

public class Promocion {
    boolean tieneTope;
    double tope;
    double acumuladasPromo;
    double factor;

    // constructor para promociones sin tope
    public Promocion(double factor) {
        this.tieneTope = false;
        this.tope = -1; 
        this.factor = factor;
    }

    // constructor para promociones con tope
    public Promocion(double factor, double tope) {
        this.tieneTope = true;
        this.tope = tope;
        this.factor = factor;
    }
}

package aed.tp2;
import java.util.ArrayList;


public class AirMiles implements SistemaAirMiles {
    private ABB<Usuario> _abbUsuarios;
    private Heap<Usuario> _usuariosPorMillasDisponibles;
    private Usuario elMasAcumulador;
    private Usuario elMasCanjeador;
    private Trie<Promocion> _promociones;

    public AirMiles() {
        Usuario cualquiera = new Usuario(0);
        _abbUsuarios = new ABB<Usuario>();
        _usuariosPorMillasDisponibles = new Heap<>(cualquiera.new comparadorPorMillas());
        _promociones = new Trie<Promocion>();
        Promocion NoPromo = new Promocion(1.0);
        _promociones.insertar("NoPromo", NoPromo);


    }

    public void registrarUsuario(int id) {
        Usuario usuarioAInsertar = new Usuario(id);
        _abbUsuarios.insertar(usuarioAInsertar);
        Handle<Usuario> handleDelHeapInsertado = _usuariosPorMillasDisponibles.encolar(usuarioAInsertar);
        usuarioAInsertar.handleDelHeap = handleDelHeapInsertado;

        if(_abbUsuarios.cardinal() == 1){
            elMasAcumulador = usuarioAInsertar;
            elMasCanjeador = usuarioAInsertar;
        }
    }

    public void registrarUsuarioConReferidor(int id, int ref) {
        Usuario usuarioAInsertar = new Usuario(id);
        _abbUsuarios.insertar(usuarioAInsertar);

        Usuario buscoReferidor = new Usuario(ref);

        Usuario insertado = _abbUsuarios.buscarNodo(usuarioAInsertar).valor;
        Usuario referidor = _abbUsuarios.buscarNodo(buscoReferidor).valor;

        insertado.millasAcumuladas += 500;
        insertado.millasDisponibles += 500;
        referidor.millasAcumuladas += 500;
        referidor.millasDisponibles += 500;

        referidor.handleDelHeap.modificar(referidor);

        Handle<Usuario> handleDelHeapInsertado = _usuariosPorMillasDisponibles.encolar(insertado);
        insertado.handleDelHeap = handleDelHeapInsertado;
        

        if(referidor.millasAcumuladas > elMasAcumulador.millasAcumuladas){
            elMasAcumulador = referidor;
        }

    }

    public void acumularMillas(int id, double distancia, String nombrePromo) {

        Usuario acumulador = _abbUsuarios.buscarNodo(new Usuario(id)).valor;
        Promocion promo = _promociones.buscar(nombrePromo);
        
        double millasPotenciales = distancia * promo.factor * acumulador.factorCat();
        double millasGanadasPromo = distancia * (promo.factor -1) * acumulador.factorCat();
        double millasVueloBase = distancia  * acumulador.factorCat();
        //Suma es la cuenta total de las millas acumuladas sin tener en cuenta tope, luego "cuenta" tendrá en cuenta el tope y cuanto de la promoción afectará 
        // a las millas
        // restantes de la promocion
        if(promo.tieneTope){
            if(millasPotenciales >= promo.tope - promo.acumuladasPromo){
                double millasAplicables = Math.min(promo.tope - promo.acumuladasPromo, millasGanadasPromo + millasVueloBase);
                acumulador.millasAcumuladas += millasAplicables;
                acumulador.millasDisponibles += millasAplicables;
                promo.factor = 1;
            }else{
                acumulador.millasAcumuladas += millasPotenciales;
                acumulador.millasDisponibles += millasPotenciales;
                promo.acumuladasPromo += millasPotenciales;
            }

            
        }else{
            acumulador.millasAcumuladas += millasPotenciales;
            acumulador.millasDisponibles += millasPotenciales;
        }

        acumulador.handleDelHeap.modificar(acumulador);

        if(acumulador.millasAcumuladas > elMasAcumulador.millasAcumuladas){
            elMasAcumulador = acumulador;
        }
        

    }

    public void canjearMillas(int id, double cantidad) {
        Usuario canjeador = _abbUsuarios.buscarNodo(new Usuario(id)).valor;

        canjeador.millasDisponibles -= cantidad;
        canjeador.millasCanjeadas += cantidad;

        canjeador.handleDelHeap.modificar(canjeador);

        if(canjeador.millasCanjeadas > elMasCanjeador.millasCanjeadas){
            elMasCanjeador = canjeador;
        }
    }

    public void transferirMillas(int origen, int destino, double cantidad) {
        Usuario transferidor = _abbUsuarios.buscarNodo(new Usuario(origen)).valor;
        Usuario recibidor = _abbUsuarios.buscarNodo(new Usuario(destino)).valor;

        transferidor.millasDisponibles -= cantidad;
        transferidor.millasCanjeadas += cantidad;
        if(transferidor.millasCanjeadas > elMasCanjeador.millasCanjeadas){
            elMasCanjeador = transferidor;
        }

        transferidor.handleDelHeap.modificar(transferidor);

        recibidor.millasDisponibles += cantidad;
        recibidor.handleDelHeap.modificar(recibidor);

        if(transferidor.destinoUnico == null){
            transferidor.destinoUnico = recibidor;
        }else{
            if(recibidor != transferidor.destinoUnico){
                transferidor.tieneDestinoUnico = false;
            }
        }

        if(recibidor.destinoUnico == null){
            recibidor.destinoUnico = transferidor;
        }else{
            if(transferidor != recibidor.destinoUnico){
                recibidor.tieneDestinoUnico = false;
            }

        }


    }

    public double consultarSaldo(int id) {
        Usuario buscado = _abbUsuarios.buscarNodo(new Usuario(id)).valor;

        return buscado.millasDisponibles;
    }

    public String consultarCategoria(int id) {
        Usuario buscado = _abbUsuarios.buscarNodo(new Usuario(id)).valor;

        double factorInt = buscado.factorCat();

        String res;

        if(factorInt == 1){
            res = "Bronce";
        }
        else if(factorInt == 1.5){
            res = "Plata";
        }
        else if(factorInt == 2){
            res = "Oro";
        }else{res = "Platino";}

        return res;
    }

    public int[] rankingMillas(int n) {
        int parametro = n > _abbUsuarios.cardinal() ? _abbUsuarios.cardinal() : n; 
        int[] res = new int[parametro];
        ArrayList<Usuario> desencolados = new ArrayList<Usuario>(parametro); 

        int i = 0;

        while (i < parametro) {
            Usuario desencolado = _usuariosPorMillasDisponibles.desencolar();
            desencolados.add(desencolado);
            res[i] = desencolado.id();
            i++;
        }
        int j = 0;
        while (j < parametro) {
            Handle<Usuario> handleDelEncolado= _usuariosPorMillasDisponibles.encolar(desencolados.get(j));
            desencolados.get(j).handleDelHeap = handleDelEncolado; 
            j++;
        }
    
        return res;
    }

    public void iniciarPromocion(String nombre, double factor) {
        Promocion promoAAgregar = new Promocion(factor);
        _promociones.insertar(nombre, promoAAgregar);
    }

    public void iniciarPromocionConTope(String nombre, double factor, double tope) {
        Promocion promoAAgregar = new Promocion(factor, tope);
        _promociones.insertar(nombre, promoAAgregar);
    }

    public void finalizarPromocion(String nombre) {
        Promocion promo = _promociones.buscar(nombre);
        if(promo != null){
        promo.factor = 1.0;
        }
    }

    public int elMasAcumulador() {
        return elMasAcumulador.id();
    }

    public int elMasCanjeador() {
        return elMasCanjeador.id();
    }

    public int[][] paresTransferidoresExclusivos() {
        int cantidadParesPosibles = (_abbUsuarios._cardinal / 2);
        ArrayList<int[]> resArray = new ArrayList<>(cantidadParesPosibles);
        ArrayList<Usuario> listaUsuarios = _abbUsuarios.iteradorInOrder();
        
        int i = 0;

        while(i < listaUsuarios.size()){
            int[] nuevaTupla = new int[2];
            
            Usuario actual = listaUsuarios.get(i);

            if(actual.tieneDestinoUnico && actual.destinoUnico !=null){
                if(actual.destinoUnico.tieneDestinoUnico && actual.destinoUnico.destinoUnico == actual){
                    if(actual.id() < actual.destinoUnico.id()){
                        nuevaTupla[0] = actual.id();
                        nuevaTupla[1] = actual.destinoUnico.id();
                        resArray.add(nuevaTupla);
                    }
           
                }
            
            }
            i++;
        }
        int[][] res = new int[resArray.size()][];

        int j = 0;
        while(j < resArray.size()){
            res[j] = resArray.get(j);
            j++;
        }

        return res;
    }



}

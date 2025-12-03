import streamlit as st

# Configuración de la página
st.set_page_config(page_title="Smart Calculator", page_icon="🧮")

# --- Funciones Auxiliares ---
def mostrar_encabezado():
    st.title("🧮 Smart Calculator")
    st.subheader("Calculadora Algebraica Inteligente")
    st.markdown("**Proyecto de:** Javier Aquevedo, Enrique Figueroa, Benjamín Ferrada")
    st.markdown("**Asignatura:** Funciones y Matrices | INACAP")
    st.markdown("---")

def ingresar_matriz_web(nombre):
    st.write(f"### Ingresar Matriz {nombre} (2x2)")
    c1, c2 = st.columns(2)
    with c1:
        a = st.number_input(f"{nombre} - Posición 1,1 (a)", value=0.0, key=f"{nombre}_a")
        c = st.number_input(f"{nombre} - Posición 2,1 (c)", value=0.0, key=f"{nombre}_c")
    with c2:
        b = st.number_input(f"{nombre} - Posición 1,2 (b)", value=0.0, key=f"{nombre}_b")
        d = st.number_input(f"{nombre} - Posición 2,2 (d)", value=0.0, key=f"{nombre}_d")
    return [[a, b], [c, d]]

def mostrar_matriz_bonita(m, nombre):
    st.latex(f"{nombre} = \\begin{{bmatrix}} {m[0][0]} & {m[0][1]} \\\\ {m[1][0]} & {m[1][1]} \\end{{bmatrix}}")

# --- Lógica Principal ---

def main():
    # Menú lateral
    menu = ["Inicio", "Suma de Matrices", "Multiplicación de Matrices", "Sistema de Ecuaciones"]
    eleccion = st.sidebar.selectbox("Seleccione Operación", menu)

    if eleccion == "Inicio":
        mostrar_encabezado()
        st.info("Seleccione una operación en el menú de la izquierda para comenzar.")
        st.write("Esta herramienta está diseñada para mostrar el **paso a paso** de operaciones algebraicas.")

    elif eleccion == "Suma de Matrices":
        st.header("Suma de Matrices 2x2")
        st.write("Fórmula: $c_{ij} = a_{ij} + b_{ij}$")
        
        col1, col2 = st.columns(2)
        with col1:
            m1 = ingresar_matriz_web("A")
        with col2:
            m2 = ingresar_matriz_web("B")

        if st.button("Calcular Suma"):
            st.markdown("---")
            st.subheader("Procedimiento Paso a Paso")
            
            r00 = m1[0][0] + m2[0][0]
            r01 = m1[0][1] + m2[0][1]
            r10 = m1[1][0] + m2[1][0]
            r11 = m1[1][1] + m2[1][1]
            
            st.write(f"**Paso 1:** Sumamos posición (1,1): ${m1[0][0]} + {m2[0][0]} = {r00}$")
            st.write(f"**Paso 2:** Sumamos posición (1,2): ${m1[0][1]} + {m2[0][1]} = {r01}$")
            st.write(f"**Paso 3:** Sumamos posición (2,1): ${m1[1][0]} + {m2[1][0]} = {r10}$")
            st.write(f"**Paso 4:** Sumamos posición (2,2): ${m1[1][1]} + {m2[1][1]} = {r11}$")
            
            resultado = [[r00, r01], [r10, r11]]
            st.success("Resultado Final:")
            mostrar_matriz_bonita(resultado, "R")

    elif eleccion == "Multiplicación de Matrices":
        st.header("Multiplicación de Matrices 2x2")
        st.write("Método: **Fila por Columna**")
        
        col1, col2 = st.columns(2)
        with col1:
            A = ingresar_matriz_web("A")
        with col2:
            B = ingresar_matriz_web("B")
            
        if st.button("Calcular Producto"):
            st.markdown("---")
            st.subheader("Procedimiento Paso a Paso")
            
            # Cálculos
            c11 = A[0][0] * B[0][0] + A[0][1] * B[1][0]
            c12 = A[0][0] * B[0][1] + A[0][1] * B[1][1]
            c21 = A[1][0] * B[0][0] + A[1][1] * B[1][0]
            c22 = A[1][0] * B[0][1] + A[1][1] * B[1][1]
            
            st.latex(r"C_{11} = (a_{11} \cdot b_{11}) + (a_{12} \cdot b_{21})")
            st.write(f"Operación: $({A[0][0]} \cdot {B[0][0]}) + ({A[0][1]} \cdot {B[1][0]}) = {c11}$")
            
            st.latex(r"C_{12} = (a_{11} \cdot b_{12}) + (a_{12} \cdot b_{22})")
            st.write(f"Operación: $({A[0][0]} \cdot {B[0][1]}) + ({A[0][1]} \cdot {B[1][1]}) = {c12}$")
            
            st.latex(r"C_{21} = (a_{21} \cdot b_{11}) + (a_{22} \cdot b_{21})")
            st.write(f"Operación: $({A[1][0]} \cdot {B[0][0]}) + ({A[1][1]} \cdot {B[1][0]}) = {c21}$")

            st.latex(r"C_{22} = (a_{21} \cdot b_{12}) + (a_{22} \cdot b_{22})")
            st.write(f"Operación: $({A[1][0]} \cdot {B[0][1]}) + ({A[1][1]} \cdot {B[1][1]}) = {c22}$")
            
            resultado = [[c11, c12], [c21, c22]]
            st.success("Resultado Final:")
            mostrar_matriz_bonita(resultado, "Producto")

    elif eleccion == "Sistema de Ecuaciones":
        st.header("Sistema de Ecuaciones Lineales (Cramer)")
        st.latex(r"\begin{cases} ax + by = c \\ dx + ey = f \end{cases}")
        
        c1, c2, c3 = st.columns(3)
        with c1:
            a = st.number_input("a (x1)", value=1.0)
            d = st.number_input("d (x2)", value=1.0)
        with c2:
            b = st.number_input("b (y1)", value=1.0)
            e = st.number_input("e (y2)", value=-1.0)
        with c3:
            c = st.number_input("c (res1)", value=5.0)
            f = st.number_input("f (res2)", value=1.0)
            
        if st.button("Resolver Sistema"):
            det_sis = (a * e) - (b * d)
            st.write(f"**1. Determinante del Sistema:** $\Delta = ({a} \cdot {e}) - ({b} \cdot {d}) = {det_sis}$")
            
            if det_sis == 0:
                st.error("El determinante es 0. El sistema no tiene solución única.")
            else:
                det_x = (c * e) - (b * f)
                det_y = (a * f) - (c * d)
                
                st.write(f"**2. Determinante de X:** $\Delta x = ({c} \cdot {e}) - ({b} \cdot {f}) = {det_x}$")
                st.write(f"**3. Determinante de Y:** $\Delta y = ({a} \cdot {f}) - ({c} \cdot {d}) = {det_y}$")
                
                x = det_x / det_sis
                y = det_y / det_sis
                
                st.success(f"Solución: x = {x}, y = {y}")
                
                st.info("Verificación:")
                st.write(f"Ec 1: ${a}({x}) + {b}({y}) = {a*x + b*y}$ (Esperado: {c})")

if __name__ == "__main__":
    main()
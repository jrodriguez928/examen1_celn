import streamlit as st
import pandas as pd
from datetime import datetime

st.set_page_config(page_title="Tienda de Electrodomesticos", layout="wide")

CATALOGO = {
    "Refrigeradora": {"precio": 15000.00, "categoria": "Cocina"},
    "Lavadora": {"precio": 12000.00, "categoria": "Lavandería"},
    "Microondas": {"precio": 2500.00, "categoria": "Cocina"},
    "Licuadora": {"precio": 800.00, "categoria": "Cocina"},
    "Aire acondicionado": {"precio": 18000.00, "categoria": "Refrigeración"},
    "Plancha": {"precio": 600.00, "categoria": "Lavandería"},
    "Televisor": {"precio": 8500.00, "categoria": "Entretenimiento"},
    "Cafetera": {"precio": 1200.00, "categoria": "Cocina"}
}

if "carrito" not in st.session_state:
    st.session_state.carrito = []
if "cliente" not in st.session_state:
    st.session_state.cliente = {"nombre": "", "rtn": "", "fecha": datetime.now().strftime("%Y-%m-%d")}

st.title("Electrodomesticos Stalyn")
st.subheader("Electrodomesticos a tu disposición con calidad 100% garantizada")

col1, col2 = st.columns([1, 1])

with col1:
    st.header("Catalogo de Productos")

    df_catalogo = pd.DataFrame([
        {
            "Producto": prod,
            "Precio": f"L. {info['precio']:,.2f}",
            "Categoría": info["categoria"]
        } for prod, info in CATALOGO.items()
    ])
    st.dataframe(df_catalogo, use_container_width=True, hide_index=True)

    precios = [info["precio"] for info in CATALOGO.values()]
    precio_min, precio_max = st.slider(
        "Filtrar por rango de precio (L.)",
        min_value=0,
        max_value=int(max(precios)) + 1000,
        value=(0, int(max(precios)) + 1000)
    )

    productos_filtrados = [
        prod for prod, info in CATALOGO.items()
        if precio_min <= info["precio"] <= precio_max
    ]

    producto_seleccionado = st.selectbox(
        "Seleccione un producto",
        productos_filtrados if productos_filtrados else ["No hay productos en este rango"]
    )
    
    if productos_filtrados:
        precio_unitario = CATALOGO[producto_seleccionado]["precio"]
        categoria = CATALOGO[producto_seleccionado]["categoria"]
        
        st.info(f"**Precio:** L. {precio_unitario:,.2f} | **Categoría:** {categoria}")

        cantidad = st.number_input("Cantidad", min_value=1, max_value=100, value=1, step=1)

        subtotal_producto = precio_unitario * cantidad
        st.write(f"**Subtotal del producto:** L. {subtotal_producto:,.2f}")

        if st.button("Agregar al carrito", type="primary"):
            item = {
                "Producto": producto_seleccionado,
                "Cantidad": cantidad,
                "Precio Unitario": precio_unitario,
                "Subtotal": subtotal_producto
            }
            st.session_state.carrito.append(item)
            st.success(f"¡{producto_seleccionado} agregado al carrito!")

with col2:
    st.header("Carrito de Compras")
    
    if st.session_state.carrito:
        df_carrito = pd.DataFrame(st.session_state.carrito)
        st.dataframe(df_carrito, use_container_width=True, hide_index=True)

        if st.button("Vaciar carrito"):
            st.session_state.carrito = []
            st.rerun()
    else:
        st.info("El carrito está vacío")

st.divider()
st.header("Resumen de Facturación")

col3, col4 = st.columns([1, 1])

with col3:
    st.subheader("Datos del Cliente")
    
    nombre_cliente = st.text_input("Nombre del cliente", value=st.session_state.cliente["nombre"])
    rtn_cliente = st.text_input("RTN / Identidad", value=st.session_state.cliente["rtn"])
    fecha_factura = st.date_input("Fecha", value=datetime.now())

    st.session_state.cliente["nombre"] = nombre_cliente
    st.session_state.cliente["rtn"] = rtn_cliente

with col4:
    st.subheader("Detalle de Compra")
    
    if st.session_state.carrito:
        subtotal_general = sum(item["Subtotal"] for item in st.session_state.carrito)
        isv = subtotal_general * 0.15
        total_pagar = subtotal_general + isv

        st.write("### Cálculos:")
        col_a, col_b = st.columns(2)
        with col_a:
            st.metric("Subtotal General", f"L. {subtotal_general:,.2f}")
            st.metric("ISV (15%)", f"L. {isv:,.2f}")
        with col_b:
            st.metric("**TOTAL A PAGAR**", f"L. {total_pagar:,.2f}", delta="Incluye ISV")

        with st.expander("Desglose"):
            st.write(f"- Subtotal: L. {subtotal_general:,.2f}")
            st.write(f"- ISV (15%): L. {subtotal_general:,.2f} × 0.15 = L. {isv:,.2f}")
            st.write(f"- **Total: L. {subtotal_general:,.2f} + L. {isv:,.2f} = L. {total_pagar:,.2f}**")
    else:
        st.warning("Agregue productos al carrito para ver el resumen de facturación")

if st.session_state.carrito and nombre_cliente:
    st.divider()
    st.header("Factura Final")
    
    factura_col1, factura_col2 = st.columns([2, 1])
    
    with factura_col1:
        st.write(f"**Cliente:** {nombre_cliente}")
        st.write(f"**RTN/ID:** {rtn_cliente if rtn_cliente else 'N/A'}")
        st.write(f"**Fecha:** {fecha_factura}")
        
        df_factura = pd.DataFrame(st.session_state.carrito)
        st.table(df_factura)
    
    with factura_col2:
        subtotal_general = sum(item["Subtotal"] for item in st.session_state.carrito)
        isv = subtotal_general * 0.15
        total_pagar = subtotal_general + isv
        
        st.write("### Totales")
        st.write(f"**Subtotal:** L. {subtotal_general:,.2f}")
        st.write(f"**ISV (15%):** L. {isv:,.2f}")
        st.write(f"### **TOTAL:** L. {total_pagar:,.2f}")
        
        if st.button("Finalizar compra", type="primary", use_container_width=True):
            st.success("¡Compra realizada con éxito! Gracias por preferir Electrodomésticos Stalyn!")
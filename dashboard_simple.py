#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Dashboard de Análisis de Ventas - Versión Simplificada
Curso: Diseño Funcional - Semestre VIII
FESC - Ingeniería de Software
Fecha: 21 de Noviembre de 2025

INSTRUCCIONES:
-------------
1. Lee todo el código antes de empezar
2. Completa las secciones marcadas con TODO
3. Ejecuta el código paso a paso para verificar
4. Personaliza colores y estilos al final
"""

import matplotlib.pyplot as plt
import pandas as pd
import numpy as np

# ============================================================================
# PASO 1: CARGAR LOS DATOS
# ============================================================================
print("=" * 60)
print("PASO 1: CARGANDO DATOS")
print("=" * 60)

# Cargar datos reales del CSV
df = pd.read_csv('sales_data_2024.csv')

print("✅ Datos cargados")
print(f"   Total de registros: {len(df)}")
print(f"   Columnas: {df.columns.tolist()}")

# ============================================================================
# PASO 2: PREPARAR LA FIGURA PRINCIPAL
# ============================================================================
print("\n" + "=" * 60)
print("PASO 2: CREANDO DASHBOARD")
print("=" * 60)

# Crear una figura grande para nuestro dashboard
fig = plt.figure(figsize=(14, 8))
fig.suptitle('DASHBOARD DE VENTAS - DISEÑO FUNCIONAL DE SOFTWARE',
             fontsize=16, fontweight='bold', color='#C5282F')

# ============================================================================
# PASO 3: CREAR 4 GRÁFICAS BÁSICAS
# ============================================================================

print("\n" + "=" * 60)
print("PASO 3: CREAR 4 GRÁFICAS BÁSICAS")
print("=" * 60)

# Gráfica 1: Ventas por Producto
ax1 = plt.subplot(2, 2, 1)
ventas_por_producto = df.groupby('Product')['Sales'].sum()
x_pos = range(len(ventas_por_producto))
ax1.bar(x_pos, ventas_por_producto.values, color="#1E00FF")
ax1.set_xticks(x_pos)
ax1.set_xticklabels(ventas_por_producto.index, rotation=90, fontsize=8)
ax1.tick_params(axis='x', labelsize=7)
ax1.set_title('Ventas por Producto')
ax1.set_ylabel('Ventas ($)')

print("✅ Gráfica 1: Ventas por Producto creada")

# Gráfica 2: Distribución por Región
ax2 = plt.subplot(2, 2, 2)
ventas_por_region = df.groupby('Region')['Sales'].sum()
colores = ["#FF000D", "#FF5E00", "#00CB2F", '#FFC107', "#0084F8"]
ax2.pie(ventas_por_region.values,
        labels=ventas_por_region.index,
        colors=colores,
        autopct='%1.1f%%')
ax2.set_title('Distribución por Región')

print("✅ Gráfica 2: Distribución por Región creada")

# Gráfica 3: Tendencia de Ventas
ax3 = plt.subplot(2, 2, 3)
ventas_diarias = df.groupby('Date')['Sales'].sum()
ax3.plot(ventas_diarias.index, ventas_diarias.values,
         color='#28A745', linewidth=2, marker='o', markersize=4)
ax3.set_title('Tendencia de Ventas Diarias')
ax3.set_xlabel('Enero - Abril 2024')
ax3.set_ylabel('Ventas ($)')
ax3.grid(True, alpha=0.3)
ax3.tick_params(axis='x', rotation=90, labelsize=7)

print("✅ Gráfica 3: Tendencia de Ventas creada")

# Gráfica 4: Top 5 Productos
ax4 = plt.subplot(2, 2, 4)
top_5_productos = ventas_por_producto.nlargest(5)
y_pos = range(len(top_5_productos))
ax4.barh(y_pos, top_5_productos.values, color="#00E5FF")
ax4.set_yticks(y_pos)
ax4.set_yticklabels(top_5_productos.index)
ax4.set_title('Top 5 Productos Más Vendidos')
ax4.set_xlabel('Ventas ($)')

print("✅ Gráfica 4: Top 5 Productos creada")

# ============================================================================
# PASO 4: AJUSTAR EL LAYOUT
# ============================================================================
print("\n" + "=" * 60)
print("PASO 4: AJUSTAR EL LAYOUT")
print("=" * 60)

plt.tight_layout(rect=[0, 0, 1, 0.95])

# ============================================================================
# PASO 5: GUARDAR Y MOSTRAR
# ============================================================================
print("\n" + "=" * 60)
print("PASO 5: GUARDANDO DASHBOARD")
print("=" * 60)

plt.savefig('mi_dashboard_ventas.png', dpi=150, bbox_inches='tight')
print("✅ Dashboard guardado como 'mi_dashboard_ventas.png'")

# Mostrar el dashboard
plt.show()

print("\n" + "=" * 60)
print("¡FELICITACIONES! HAS COMPLETADO TU PRIMER DASHBOARD")
print("=" * 60)

# ============================================================================
# EJERCICIOS ADICIONALES (OPCIONAL)
# ============================================================================
"""
RETOS PARA MEJORAR TU DASHBOARD:
--------------------------------
1. Cambia los colores de las gráficas
2. Agrega más información a los títulos
3. Modifica el tamaño de la figura
4. Experimenta con diferentes tipos de gráficas
5. Agrega una quinta gráfica con información adicional

PREGUNTAS DE COMPRENSIÓN:
-------------------------
1. ¿Qué hace la función groupby()?
2. ¿Para qué sirve tight_layout()?
3. ¿Cómo cambiarías el tamaño de la figura?
4. ¿Qué diferencia hay entre plot() y bar()?
5. ¿Cómo agregarías una leyenda a las gráficas?
"""
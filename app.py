import numpy as np
import matplotlib.pyplot as plt
import matplotlib.animation as animation

def animar_y_guardar_final(v_barco=6.0, v_rio=4.0, ancho_rio=25.0, nombre_archivo="cruce_rio_detallado.mp4"):
    # --- CÁLCULOS FÍSICOS ---
    if v_barco <= v_rio:
        print("Error: El barco debe ser más rápido que el río.")
        return

    theta_rad = np.arcsin(v_rio / v_barco)
    vec_rio = np.array([v_rio, 0])
    vec_barco = np.array([-v_barco * np.sin(theta_rad), v_barco * np.cos(theta_rad)])
    vec_resultante = vec_barco + vec_rio

    tiempo_total = ancho_rio / vec_resultante[1]
    fps = 30
    dt = 1 / fps 
    total_frames = int(tiempo_total * fps) + 45 # 1.5s extra al final

    # --- CONFIGURACIÓN DE GRÁFICA ---
    fig, ax = plt.subplots(figsize=(9, 9))
    ax.set_xlim(-v_barco - 3, v_barco + 3)
    ax.set_ylim(-3, ancho_rio + 7)
    ax.set_aspect('equal')
    ax.grid(True, linestyle=':', alpha=0.6)
    
    ax.axhline(0, color='saddlebrown', lw=5, label='Orilla Salida')
    ax.axhline(ancho_rio, color='forestgreen', lw=5, label='Orilla Destino')

    # Elementos de la animación
    punto_barco, = ax.plot([], [], 'ko', markersize=10, zorder=10)
    rastro_linea, = ax.plot([], [], 'r--', alpha=0.3, lw=1)
    rastro_x, rastro_y = [], []

    # Vectores
    Q_barco = ax.quiver(0, 0, *vec_barco, color='blue', scale=1, scale_units='xy', label=r'$\vec{v}_{barco}$')
    Q_rio = ax.quiver(0, 0, *vec_rio, color='cyan', scale=1, scale_units='xy', label=r'$\vec{v}_{rio}$')
    Q_res = ax.quiver(0, 0, *vec_resultante, color='red', scale=1, scale_units='xy', label=r'$\vec{v}_{resultante}$')

    # --- ETIQUETAS DINÁMICAS ---
    # Texto para el tiempo y las coordenadas
    texto_info = ax.text(0.02, 0.95, '', transform=ax.transAxes, fontsize=12, 
                         bbox=dict(facecolor='white', alpha=0.7, edgecolor='gray'))

    ax.legend(loc='upper right')
    ax.set_title(f"Cinemática Vectorial: Cruce con Ángulo de {np.degrees(theta_rad):.1f}°")

    def update(frame):
        t = frame * dt
        finalizado = False
        if t > tiempo_total: 
            t = tiempo_total 
            finalizado = True
        
        pos = vec_resultante * t
        punto_barco.set_data([pos[0]], [pos[1]])
        
        rastro_x.append(pos[0])
        rastro_y.append(pos[1])
        rastro_linea.set_data(rastro_x, rastro_y)

        # Mover flechas
        Q_barco.set_offsets(pos)
        Q_res.set_offsets(pos)
        Q_rio.set_offsets(pos + vec_barco)

        # Actualizar texto dinámico
        estado = "¡LLEGADA!" if finalizado else "En tránsito..."
        texto_info.set_text(f'Tiempo: {t:.2f}s\nPosición: ({pos[0]:.2f}, {pos[1]:.2f})\nEstado: {estado}')

        return punto_barco, rastro_linea, Q_barco, Q_rio, Q_res, texto_info

    # --- GUARDADO ---
    print(f"Generando video con telemetría en {nombre_archivo}...")
    ani = animation.FuncAnimation(fig, update, frames=total_frames, interval=1000/fps, blit=True)

    try:
        escritor = animation.FFMpegWriter(fps=fps, bitrate=2000)
        ani.save(nombre_archivo, writer=escritor)
        print(f"Archivo '{nombre_archivo}' exportado exitosamente.")
    except Exception as e:
        print(f"Error con FFmpeg: {e}. Guardando como GIF...")
        ani.save(nombre_archivo.replace('.mp4', '.gif'), writer='pillow', fps=fps)

    plt.show()

# Ejecutar la versión final
animar_y_guardar_final()
package com.example.demo.models;
import jakarta.persistence.*;
import lombok.Data;
import java.time.LocalDateTime;

@Entity
@Table(name = "usuarios")
@Data
public class Usuario {

    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    @Column(name = "id_usuario")
    private Long idUsuario;

    private String nombre;
    private String apellido;
    private String email;

    @Column(name = "fecha_nacimiento") 
    private LocalDateTime fechaNacimiento;

    @ManyToOne
    @JoinColumn(name = "rol_usuario", referencedColumnName = "id_rol")
    private Rol rol;

    @ManyToOne
    @JoinColumn(name = "id_carrera", referencedColumnName = "id_carrera")
    private Carrera carrera;
}
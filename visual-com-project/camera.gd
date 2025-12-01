extends CharacterBody2D

@export var sprite: Sprite2D
@export var camera: Camera2D

const speed = 1200
const zoom_speed = 0.5

func _physics_process(_delta: float) -> void:
	var direction = Movement.movement_input()
	Movement.set_zoom()
	velocity = direction * speed
	
	if Movement.zoom_in:
		camera.zoom = lerp(camera.zoom, camera.zoom + Vector2(0.1, 0.1), zoom_speed)
		Movement.zoom_in = false
	elif Movement.zoom_out:
		camera.zoom = lerp(camera.zoom, camera.zoom - Vector2(0.1, 0.1), zoom_speed)
		Movement.zoom_out = false
		
	move_and_slide()

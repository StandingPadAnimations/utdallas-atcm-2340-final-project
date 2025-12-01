class_name DirectionSwitch
extends Area2D

@export var direction: Vector2
@export var previous_direction: Vector2

var entered = false

func _on_area_entered(area: Area2D) -> void:
	if area is Switcher:
		if not entered:
			print("new direction")
			Movement.set_direction(direction)
			entered = true
		else:
			print("old direction")
			Movement.set_direction(previous_direction)
			entered = false

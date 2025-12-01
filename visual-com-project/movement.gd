class_name Movement

static var direction_forward: Vector2
static var direction_backward: Vector2

static var zoom_in = false
static var zoom_out = false

static func movement_input() -> Vector2:
	if Input.is_action_pressed("move_forward"):
		return direction_forward
	elif Input.is_action_pressed("move_back"):
		return direction_backward
	return Vector2.ZERO
	
static func set_zoom() -> void:
	if Input.is_action_pressed("zoom_in"):
		zoom_in = true
		zoom_out = false
	elif Input.is_action_pressed("zoom_out"):
		zoom_out = true
		zoom_in = false
	
static func set_direction(dir: Vector2) -> void:
	direction_forward = dir
	direction_backward = -dir

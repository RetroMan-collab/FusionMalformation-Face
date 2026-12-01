def clamp(val, min_val=0.0, max_val=1.0):
	return max(min_val, min(max_val, val))

def onOffToOn(channel, sampleIndex, val, prev):
	return

def whileOff(channel, sampleIndex, val, prev):
	return

def onOnToOff(channel, sampleIndex, val, prev):
	return

def whileOn(channel, sampleIndex, val, prev):
	return

def onValueChange(channel, sampleIndex, val, prev):
	ft = op('select3')
	circle = op('circle1')

	if ft is None or circle is None:
		return

	# Récupère les valeurs courantes des 3 axes (0 si un canal est absent)
	rx = ft['face1:rx'][sampleIndex] if ft['face1:rx'] else 0.0
	ry = ft['face1:ry'][sampleIndex] if ft['face1:ry'] else 0.0
	rz = ft['face1:rz'][sampleIndex] if ft['face1:rz'] else 0.0

	# Normalise [-45°, +45°] vers [0.0, 1.0] (0.5 = visage face caméra)
	max_angle = 45.0
	r = clamp(0.5 + (rx / max_angle) * 0.5)
	g = clamp(0.5 + (ry / max_angle) * 0.5)
	b = clamp(0.5 + (rz / max_angle) * 0.5)

	circle.par.fillcolorr = r
	circle.par.fillcolorg = g
	circle.par.fillcolorb = b
	return
print('converts the hsv hue value (0-360) to the value used for hue/saturation in adjustments (-180 to 180)\nthat is in paint.net. its at least mostly accurate')
while True:
    hue=int(input('\ninput hue>>'))
    if hue>180:
        hue=-180-(180-hue)
    print(hue)
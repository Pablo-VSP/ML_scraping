def generate_mexico_grid(step=0.1):

    lat_start = 14
    lat_end = 33

    lon_start = -118
    lon_end = -86

    grid = []

    lat = lat_start

    while lat < lat_end:

        lon = lon_start

        while lon < lon_end:

            grid.append((lat, lon))

            lon += step

        lat += step

    return grid
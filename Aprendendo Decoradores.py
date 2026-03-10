import time

def duration(base):
    def seconds(*args):
        start = time.time()
        print('3...')
        time.sleep(1)
        print('2...')
        time.sleep(1)
        print('1...')
        time.sleep(1)
        base(*args)
        end = time.time()
        print(f'Mission duration: {end-start} seconds')
    return seconds

@duration
def probe(Planet):
    print(f'Launching probe towards {Planet}...')

@duration
def satellite(orbit, velocity):
    print(f'Deploying satellite into {orbit} orbit at {velocity}km/h...')

probe('Mars')
satellite('Polar', 800)
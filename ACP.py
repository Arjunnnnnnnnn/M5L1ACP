class dog:
    a='\ndog is animal'
    def __init__(self):
            self.breed=input('Enter dog breed : ')
            self.colour=input('Enter colour of the dog : ')
            self.breed1=input('Enter dog breed : ')
            self.colour1=input('Enter colour of the dog : ')
    def write(self):
        print('\nInfo given is...')
        print('\nFirst Dog Breed :', self.breed)
        print('Colour of first dog :', self.colour)
        print('\nSecond Dog Breed :', self.breed1)
        print('Colour of the other dog :', self.colour1)

kutta=dog()   
print(kutta.a)
kutta.write()
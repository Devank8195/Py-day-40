def calculate(billamount,tippercentage):
    total=billamount*(1+0.01*tippercentage)
    total=round(total,2)
    print(f'please pay ${total}')
calculate(150,10)
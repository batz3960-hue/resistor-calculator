import time
import logging
import datetime
import csv 
import os
import argparse






logging.basicConfig(filename ='resistor.log', level = logging.INFO)

def timer_dec(base_fun):
        def enhanced_func(*args , **kwargs):
            start_time = time.time()
            result = base_fun(*args, **kwargs)
            end_time = time.time()
            logging.info(f"Task time:{end_time - start_time} ")
            return result
        return enhanced_func




class Resistor:

    # band color mapping
    color = {
        "black" : 0,
        "brown" : 1,
        "red"   : 2,
        "orange": 3,
        "yellow": 4,
        "green" : 5,
        "blue"  : 6,
        "violet": 7,
        "grey"  : 8,
        "white" : 9,
    }
    multiplier_map = {
        "black" : 10**0,
        "brown" : 10**1,
        "red"   : 10**2,
        "orange": 10**3,
        "yellow": 10**4,
        "green" : 10**5,
        "blue"  : 10**6,
        "violet": 10**7,
        "grey"  : 10**8,
        "white" : 10**9,
        "gold"  : 10**-1,
        "silver": 10**-2
    }

   
    def __init__(self, band1, band2, multiplier):
        self.band1 = band1.strip().lower()
        self.band2 = band2.strip().lower()
        self.multiplier = multiplier.strip().lower()

    
        

    
    def calculate_resistance(self):
        try:
            digit1 = self.color[self.band1]
            digit2 = self.color[self.band2]
            multiplier = self.multiplier_map[self.multiplier]
        except KeyError as e:
            logging.warning(f"Invalid color entered: {e}")
            return f"Invalid color: {e}. Please use a valid resistor color,"
        base_value = 10*digit1 + digit2
        resistance = base_value * multiplier

        # multiplier calculation into K, M , G ohms
        if multiplier >= 10**3 and multiplier < 10**6:
            logging.info(f"Resistance calculated: {resistance} kΩ")
            return f"{resistance/10**3}kΩ"
        elif multiplier >= 10**6 and multiplier < 10**9:
            logging.info(f"Resistance calculated: {resistance} MΩ")
            return f"{resistance/10**6}MΩ"
        elif multiplier >= 10**9 :
            logging.info(f"Resistance calculated: {resistance} GΩ")
            return f"{resistance/10**9}GΩ"
        else:
            logging.info(f"Resistance calculated: {resistance} Ω")
            return f"{resistance}Ω"

    @timer_dec
    def timed_resistance(self):
        return self.calculate_resistance()
        
    def __repr__(self):
        return f"Resistor color bands( band1: {self.band1} | band2: {self.band2} | band3/Multiplier: {self.multiplier})"

       
    def __str__(self):
        return f"The resistance of the given resistor is {self.calculate_resistance()}"

class PrecisionResistor(Resistor):

    tolerance_map = {
        "black" : "",
        "brown" : "±1%",
        "red"   : "±2%",
        "orange": "±3%",
        "yellow": "±4%",
        "green" : "±0.5%",
        "blue"  : "±0.25%",
        "violet": "±0.1%",
        "grey"  : "±0.05%",
        "white" :  "",
        "gold"  : "±5%",
        "silver": "±10%",
        ""      : "±20%",
    }
    def __init__(self, band1, band2, multiplier, tolerance ):
        super().__init__(band1 , band2 , multiplier)
        self.tolerance = tolerance.strip().lower()

    @timer_dec
    def tolerance_calculation(self):
        tolerance = self.tolerance_map[self.tolerance]
        logging.info(f"Tolerance: {tolerance}")
        return f"{tolerance}"
        

    def __str__(self):
        return super().__str__() + f" {self.tolerance_calculation()}"
    
    def __repr__(self):
        return super().__repr__() + f" and the tolerance band: {self.tolerance}"
    

def write_to_csv(resistor):
    try:
        with open ('resistor.csv', 'a', newline ="", encoding= 'utf-8') as csv_file:
            writer = csv.DictWriter(csv_file, fieldnames=['band1','band2',      'multiplier','tolerance' , 'result', 'timestamp'] )
            
            if os.path.getsize('resistor.csv') == 0:
                    writer.writeheader()
            
            writer.writerow({
               'band1': resistor.band1,
                'band2': resistor.band2,
                'multiplier': resistor.multiplier,
                'tolerance': resistor.tolerance,
               'result': resistor.calculate_resistance(),
                'timestamp': datetime.datetime.now()
    })
            logging.info("Entry written to CSV sucessfully")
    except Exception as e:
        logging.error(f"Failed to write to CSV: {e}")




parse =argparse.ArgumentParser(description=  "Resistance calculator")
parse.add_argument('--band1' ,type= str, help="First color" )
parse.add_argument('--band2', type= str, help= "Second color" )
parse.add_argument('--multiplier',type= str, help= "Multiplier color")
parse.add_argument('--tolerance',type= str, help= "tolerance color")

args = parse.parse_args()


r1 = PrecisionResistor(args.band1, args.band2, args.multiplier, args.tolerance)

write_to_csv(r1)
print(str(r1))
print(repr(r1))
# empty log for data storing
log = []

#data entry to log
log.append(f"{r1.band1}, {r1.band2}, {r1.multiplier}, {r1.tolerance} --> {str(r1)}")

#generator to look through log
def stream_log(log):
    for entry in log:
        yield entry

for value in stream_log(log):
    print(value)



import pandas as pd
import numpy as np 
from typing import List,Set
from matplotlib import pyplot as plt

from files.read_files import read_csv


def main():
    
    column: pd.Series = pd.Series([1,2,3,4], name="Numeros")
    print(column[0])

    data_frame: pd.DataFrame = pd.DataFrame({
        "names": ["jose", "daniel", "flavio", "maria", "ana", "carlos", "luiz", "fernanda", "paulo", "juliana", "roberto", "aline", "ricardo"],
        "age": np.array([10, 20, 30, 25, 22, 35, 28, 19, 40, 32, 27, 23, 31], dtype=np.uint8),
        "status": ["Ativo", "Inativo", "Bloqueado", "Ativo", "Ativo", "Inativo", "Bloqueado", "Ativo", "Inativo", "Ativo", "Bloqueado", "Ativo", "Inativo"]
    })


    print(data_frame.loc[:, 'names':'age'])

    print(data_frame[(data_frame['age'] > 30) & (data_frame['status'] == 'Ativo')])

    data_frame["level"] = data_frame["age"].apply(lambda x: "Senior" if x > 30 else "Junior")

    print(data_frame.loc[:, 'names':'level']) 

if __name__ == "__main__":
    main()
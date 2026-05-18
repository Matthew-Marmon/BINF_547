#matthew Marmon
#2/17/2024
#this function downloads the catsite data from the BMC Bioinformatics website and saves the to variables x,t, and names
#(http://bmcbioinformatics.biomedcentral.com/articles/10.1186/1471-2105-7-312)
from scipy.io import arff
import pandas as pd
from io import StringIO
import bmes_ahmet_loader
import bmes
import numpy as np
def loadcatsite():
    arffile=bmes.downloadurl('http://sacan.biomed.drexel.edu/lib/exe/fetch.php?rev=&media=course:ml:nn:hwnn.catsite:NataliaPetrova.catsite.arff','NataliaPetrova.catsite.arff')
    data = arff.loadarff(arffile)
    df = pd.DataFrame(data[0])
    ## amino acidd 'ARNDCQEGHILKMFPSTWYV'
    #one-hot encode the amino acid sequence
    aa = 'ARNDCQEGHILKMFPSTWYV'
    df['AAName1LetterCode'] = df['AAName1LetterCode'].apply(lambda x: x.decode('utf-8') if isinstance(x, bytes) else x)
    def one_hot_encode(seq):
        encoding = np.zeros((len(seq), len(aa)))
        for i, c in enumerate(seq):
            if c in aa:
                encoding[i, aa.index(c)] = 1  
        return encoding.flatten()

    # Apply one-hot encoding
    ohe_data = np.vstack(df['AAName1LetterCode'].apply(one_hot_encode))  

    ohe_df = pd.DataFrame(ohe_data, columns=[f"{i}_{a}" for i in range(len(df['AAName1LetterCode'][0])) for a in aa])

    # Merge the encoded columns with the original dataframe (excluding original sequence column)
    df = df.drop(columns=['AAName1LetterCode'])
    df = pd.concat([df, ohe_df], axis=1)
    df = df.fillna(0)
    x = df.iloc[:, :-1].values  
    t = df.iloc[:, -1].values   
    names = df.columns          
    
    return x, t, names


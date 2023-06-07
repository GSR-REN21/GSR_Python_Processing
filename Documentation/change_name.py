#////////////////////////////////
#-------Requiered Libraries------
#////////////////////////////////

import numpy as np
import pandas as pd
import sys
import os
from pathlib import Path



class change_name():

    def __init__(self):
        self.path = os.path.dirname(os.path.realpath(__file__))

    def get_folders(self):
        root = self.path
        l = []
        for path, subdirs, files in os.walk(root):
            l = subdirs
            break
        return l

            # print(subdirs)

            # for name in files:
            #     path_temp = os.path.join(path, name)
            #     string_path = str(path_temp)
            #     print(string_path)
            #     try:
            #         if string_path[-3::] == "csv":
            #             l_base = string_path.rsplit("IEA_2021_", 1)
            #             string_path_rename = l_base[0] + "IEA_" + l_base[1]
            #             # Rename
            #             os.rename(string_path, string_path_rename)
            #     except:
            #         print("not made it")


if __name__ == "__main__":
    obj = change_name()
    l = obj.get_folders()
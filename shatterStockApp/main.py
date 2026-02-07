import os.path

from logic import CSV_for_Shutterstock
from logic import geminiApi
from logic import promts
from logic import configReader
from datetime import datetime

csvForSchutterstock_obj = CSV_for_Shutterstock.CSV_for_schutterstock()
geminiApi_obj = geminiApi.GeminiApi()
promts_obj = promts.PROMTS()
configReader_obj = configReader.ConfigReader()

main_file_dict_list = csvForSchutterstock_obj.liste_dateien_als_dicts()

config_dict = configReader_obj.read_config("config/config.txt")
fileIn_dir = os.path.join(config_dict["DataDir"],"filesIn")
filesResult_dir = os.path.join(config_dict["DataDir"],"filesResult")
for main_file_dict in main_file_dict_list:
    file_path = os.path.join(fileIn_dir,main_file_dict['Filename'])
    gemini_result = geminiApi_obj.frag_gemini_mit_bild(file_path,promts_obj.SHUTTERSTOCK_PROMT_V1)
    gemini_result_list = gemini_result.split("\n")
    for gemini_result_element in gemini_result_list:
        if gemini_result_element != "":
            key = gemini_result_element.split("#")[0]
            val = gemini_result_element.split("#")[1]
            main_file_dict[key] = val

csvForSchutterstock_obj.erstelle_csv_aus_dateiliste(main_file_dict_list,os.path.join(filesResult_dir,datetime.now().strftime("%Y%m%d%H%M%S"))+".csv")




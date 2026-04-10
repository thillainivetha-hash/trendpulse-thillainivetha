#Task 2 — Clean the Data & Save as CSV

#import the necessary libraries - pandans , datetime ,json,os
import json
import os
import pandas as pd
from datetime import datetime ,date

def load_json_file(file_name):
    '''
        This function loads the data in the file as json data and save it .
        input = filename
        output = data in the file as json
    '''
    with open(file_name,'r',encoding='utf-8') as file:
        data=json.load(file)
    return data

def convert_json_to_dataframe(data):
    '''
        This function converts given json data to pandas 
        input = data
        output = dataframe 
    '''
    df=pd.DataFrame(data).T #Transpose the rows and columns accordingly
    return df

def clean_data(df):
    '''
        This function does data cleaning 
        1. checks the data types iof score and num_comments are int if not converts to int
        2.removes the duplicates with same post_id
        3.remove rows where post_id or  title or  score  is null
        4.remove the row if score is less than 5
        5.strips the extra spaces from thr title column

        returns = the cleaned dataframe
    '''
    #check dtypes of scroes and num_comments
    if not (df['score'].dtypes == 'dtype(int64)' and df['num_comments']=='dtpye(int64)'):
        df['score']=pd.to_numeric(df['score'],errors='coerce')
        df['num_comments']=pd.to_numeric(df['num_comments'],errors='coerce')

    #REMOVE DUPLICATES WITH SAME POST_ID
    df_drop_duplicates=df.drop_duplicates(subset='post_id')
    print("After removing duplicates:",len(df_drop_duplicates))

    #REMOVE ROWS WHERE POSTID ,TITLE OR SCORE IS NULL
    df_remove_nulls=df_drop_duplicates.dropna(subset=['post_id', 'title','score'])
    print("After removing nulls:",len(df_remove_nulls))

    #REMOVE THE ROW IF SCORE IS LESS THAN 5
    df_remove_nulls.drop(df[df_remove_nulls['score'] < 5].index, inplace=True)
    print("After removing low scores: ",len(df_remove_nulls))

    #STRIP EXTRA SPACES FROM THE TITLE COLUMN
    df_remove_nulls['title']=df_remove_nulls['title'].str.strip()
    return df_remove_nulls


def save_as_csv(df_cleaned):
    '''
        This function saves the dataframe as csv file
        input = cleaned datafram
        returns = file_name of csv file
    '''
    folder="data"
    file_name=os.path.join(folder,"trends_clean.csv")
    with open(file_name,'w',encoding="utf-8") as file:
        df.to_csv(file,index=False)
    return file_name

def print_summary(df):
    '''
        This function prints the summary 
        -Number of stories per category

        input = dataframe
        returns = None
    '''
    print("\nStories per category:")
    category_counts=df['category'].value_counts()
    print(category_counts.to_string(header=False) )


##input folder and filename
folder="data"
file_name=os.path.join(folder,f"trends_{date.today().strftime("%Y%m%d")}.json")

#load the json file
data=load_json_file(file_name)
#convert to dataframe
df=convert_json_to_dataframe(data)
print(f" Loaded {len(df)} stories from {file_name}\n\n")

#clean the data
df_cleaned=clean_data(df)
#save it as csv
file_name_csv=save_as_csv(df_cleaned)
print(f"\n\nSaved {len(df_cleaned)} rows to {file_name_csv}")

#print the summary
print_summary(df_cleaned)






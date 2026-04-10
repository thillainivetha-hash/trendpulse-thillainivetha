#Task 3 — Analysis with Pandas & NumPy

#import the necessary libraries
import json
import pandas as pd
import os


def load_csv_file_explore(filename):
    '''
        This function loads the csv file data as dataframe and save it .
        prints a summary :
            -first 5 rows
            -Average score
            -Average comments
        
        input = filename
        returns = dataframe
    '''
    df=pd.read_csv(filename)
    shape_data=df.shape
    print("Loaded data:",shape_data)
    print("\nFirst 5 rows:\n",df.head())
    print("\n\nAverage Score:",df['score'].mean())
    print("Average comments:",df['num_comments'].mean())
    return df

def basic_analysis_numpy(df):
    '''
        This function prints the numpy stats
            - Mean scroe
            - Median score
            - Std deviation
            - Max score
            - Min score
            - Most stories in which category along with the count
            - Most commented story along with the title and the count

        input = dataframe
        returns = None
    '''
    print("\n\n--- NumPy Stats ---\n")
    print("Mean score\t:",df['score'].mean())
    print("Median score\t:",df['score'].median())
    print("Std deviation\t:",df['score'].std())
    print("Max score\t:",df['score'].max())
    print("Min score\t:",df['score'].min())

    most_stories_count=df['category'].value_counts().max()
    most_stories=df['category'].value_counts().idxmax()
    print("\n\nMost stories in:  "+most_stories+" ("+str(most_stories_count)+")")

    top_id=df['num_comments'].idxmax()
    top_title = df.loc[top_id, 'title']
    top_comments = df.loc[top_id, 'num_comments']
    print("\n\nMost commented story:",f"\"{top_title}\"",f"- {top_comments:,} comments")


def add_new_columns(df):
    '''
        This function adds these two new columns to the DataFrame:
            - engagement : num_comments / (score + 1) — how much discussion a story gets per upvote
            - is_popular : True if score > average score, else False
        input = dataframe
        returns = the updated dataframe
    '''
    df['engagement']=df['num_comments']/df['score']+1
    df['is_popular']=df['score']>df['score'].mean()
    return df

def save_to_csv(df):
    '''
        this function saves the dataframe into a csv file
        input = dataframe
        return = csv filename
    '''
    folder="data"
    filename=os.path.join(folder,'trends_analysed.csv')
    with open(filename,'w',encoding='utf-8') as file:
        df.to_csv(filename,index=False)
    return filename


##folder and filename of the inputs
folder="data"
filename=os.path.join(folder,"trends_clean.csv")

#load and explore the data
df=load_csv_file_explore(filename)

#do basic numpy analysis
basic_analysis_numpy(df)

#add new columns to the dataframe
df=add_new_columns(df)

#save the data to csv file
filename_csv=save_to_csv(df)
print("Saved to ",filename_csv)
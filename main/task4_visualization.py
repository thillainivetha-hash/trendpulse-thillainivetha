#Task 4 — Visualizations

#import necessary libraries
import json
import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

def setup(filename):
    '''
        This function :
            - Load data/trends_analysed.csv into a DataFrame
            - Create a folder called outputs/ if it doesn't exist
        
        input = filename
        returns = the dataframe and the output folder name
    '''
    output_folder=os.path.join("data","outputs")
    if not os.path.exists(output_folder):
        os.makedirs(output_folder)
    with open(filename,'r',encoding='utf-8') as file:
        data=pd.read_csv(filename)
    df=pd.DataFrame(data)
    return df,output_folder

def top_10_stories_by_score(df):
    '''
        This function:
            - Creates a horizontal bar chart showing the top 10 stories by score
            - Uses the story title on the y-axis (shortens the titles longer than 50 characters)
            - Added a title and axis labels
            - Saves  as outputs/chart1_top_stories.png

        input = dataframe
        returns NONE
    '''
    top_10_stories=df.sort_values(by='score',ascending=False)
    top_10_stories=top_10_stories[:10]#top 10 stories
    #shorten the title
    top_10_stories['short_title'] = top_10_stories['title'].apply(lambda x: x[:50] + "..." if len(x) > 50 else x)
    plt.figure(figsize=(10,6))
    plt.barh(top_10_stories['short_title'],top_10_stories['score'])#orizontal bar chart
    plt.title("TOP 10 STORIES BY SCORE")    
    plt.ylabel("Title")
    plt.xlabel('Score')
    plt.tight_layout()
    filename=os.path.join('data','outputs','chart1_top_stories.png')
    plt.savefig(filename)
    plt.show()

def stories_per_category(df):
    '''
        This function:
            - Creates a bar chart showing how many stories came from each category
            - Uses a different colour for each bar
            - Adds a title and axis labels
            - Saves as outputs/chart2_categories.png

        input = dataframe
        return NONE
    '''
    category_counts = df['category'].value_counts().reset_index()
    category_counts.columns = ['Category', 'Count']

    plt.figure(figsize=(8,6))
    sns.barplot(data=category_counts, x='Category', y='Count', palette='Set2')
    plt.title("Number of Stories per Category")
    plt.xticks(rotation=45, ha='right')
    plt.ylabel("COUNT")
    plt.xlabel('CATEGORY')
    plt.tight_layout()
    filename=os.path.join('data','outputs','chart2_categories.png')
    plt.savefig(filename)
    plt.show()

def score_vs_comments(df):
    '''
        This function:
            - Creates a scatter plot with score on the x-axis and num_comments on the y-axis
            - Colours the dots differently for popular vs non-popular stories (use the is_popular column)
            - Adds a legend, title, and axis labels
            - Saves as outputs/chart3_scatter.png

        input = dataframe
        returns = None

    '''
    sns.scatterplot(data=df,x="score",y="num_comments",hue="is_popular",palette={True: "blue", False: "red"}, s=100)
    plt.title("Score vs Comments")
    plt.xlabel("Score")
    plt.ylabel("Number of Comments")
    plt.legend(title="Popularity") 
    plt.tight_layout()
    filename = os.path.join("data", "outputs", "chart3_scatter.png")
    plt.savefig(filename)
    plt.show()


#filename of the input
filename=os.path.join("data","trends_analysed.csv")

##setup and load dataframe
df,output_folder=setup(filename)

#Chart 1: Top 10 Stories by Score
top_10_stories_by_score(df)
#Chart 2: Stories per Category
stories_per_category(df)
# Chart 3: Score vs Comments 
score_vs_comments(df)
    
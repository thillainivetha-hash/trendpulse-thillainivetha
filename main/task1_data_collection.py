#TASK 1- DATA COLLECTION

#IMPORT THE NECESSARY LIBRARIES
import json
import requests
import regex as re
import time
import os
from datetime import datetime,date


#FETCH THE TOP STORY IDS USING THE API CALL
def fetch_top_story_ids():
    '''
        This fetches the top story ids (atmost 500) using the request.get() function .
        The resultant data is got in the json format

        returns: the story ids (story_ids)
    '''
    headers={
        "User-Agent": "TrendPulse/1.0"
    }
    try:
        response = requests.get(url="https://hacker-news.firebaseio.com/v0/topstories.json",headers=headers)
        story_ids=response.json()
        story_ids=story_ids[:500]
        return story_ids
    except Exception as e:
        print(str(e))



#FETCH EACH STORY DETAIL 
def fetch_each_story_detail_per_category(story_ids,categories):
    '''
        This function fetches each story detail allocates a category if found and retreives the necessary information(the seven fields) .
        
        Inputs: story_ids , categories

        Returns:collected_stories 

        what it does: per category - loops around all the story ids , 
                checks if keywords related to the particular category are present and then allocates the category 
                stores the information:
                    fields:
                        post_id, title, category, score,n num_comments, author, collected_at
                in the collected_stories dictionary (max 25/category)

        Error: If a request fails, prints a message and moves on 

    '''
    try:
        collected_stories={}
        for category,keywords in categories.items():
            pattern=r"\b(" + "|".join(keywords) + r")\b"
            count=0
            for id in story_ids:
                my_data={}

                #api call to fetch each story detail
                url=f"https://hacker-news.firebaseio.com/v0/item/{id}.json"
                try:
                    response=requests.get(url=url,headers={"User-Agent": "TrendPulse/1.0"})
                except Exception as e:
                    continue
                data=response.json()
                title=data['title']

                #matches the keywords of category to the  words in title text
                match=re.search(pattern,title, flags=re.IGNORECASE)
                if match:
                    my_data['post_id']=id
                    my_data['title']=title
                    my_data['category']=category
                    my_data['score']=data['score']
                    my_data['num_comments']=data['descendants']
                    my_data['author']=data['by']
                    my_data['collected_at']=datetime.now().isoformat()
                    collected_stories[f"{id}"]=my_data
                    count+=1
                #breaks if count reaches 25 /category
                if count==25:
                    break
            #Wait 2 seconds between each category-one sleep per category loop
            time.sleep(2)
        return collected_stories
    except Exception as e:
        print(str(e))

    
#SAVE TO JSON FILE
def write_to_the_file(stories):
    '''
        this function writes the  dict to json file
        input : stories(dict)
        returns: file_name        
    '''
    folder="data"
    #if folder was not there creates one
    if not os.path.exists(folder):
        os.makedirs(folder)
        print("Folder data was created")
    #create file name with current date stamp and correct path
    file_name=os.path.join(folder,f"trends_{date.today().strftime("%Y%m%d")}.json")
    with open(file_name,'w+',encoding="utf-8") as file:
        json.dump(stories,file,indent=4)
    return file_name
        
    
    
#category and their respective keywords that matches to them
category={
          'technology':	['AI', 'software', 'tech', 'code', 'computer', 'data', 'cloud', 'API', 'GPU', 'LLM'],
          'worldnews':['war', 'government', 'country', 'president', 'election', 'climate', 'attack', 'global'],
          'sports':	['NFL', 'NBA', 'FIFA', 'sport', 'game', 'team', 'player', 'league', 'championship'],
          'science': ['research', 'study', 'space', 'physics', 'biology', 'discovery', 'NASA', 'genome'],
          'entertainment': ['movie', 'film', 'music', 'Netflix', 'game', 'book', 'show', 'award', 'streaming']}
#fetch top story
story_ids=fetch_top_story_ids()
#fetch each story detail and save it in dict
stories=fetch_each_story_detail_per_category(story_ids,category)
#save dict to json file
file_name=write_to_the_file(stories)
#console messsage 
print(f"Collected {len(stories)} stories. Saved to {file_name}")
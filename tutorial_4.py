def analyze_trends(tweets, banned_tags):
    # for tweet in tweets:
    #     splitted_tweet = tweet.split()
    long_string=" ".join(tweets)
    # list_str=long_string.split(" ")
    hashtag_list=[word.lower().strip("!?") for word in long_string.split() if word[0]=="#"]
    allowed_hashtags=[hashtag for hashtag in hashtag_list if hashtag not in banned_tags]
    counts={}
    for allowed_hashtag in allowed_hashtags:
        counts[allowed_hashtag] = counts.get(allowed_hashtag, 0) + 1
    # (for allowed_hashtag in allowed_hashtags):

    
                
    result = [(tag, counts.get(tag)) for tag in set(allowed_hashtag)]
    result=list(counts.items())
    # counts=list(counts)
    # print(counts)
    result.sort(key=lambda tag: (-tag[1], tag[0]))
    return result[:3]
    
    


# tweets = [
#     "I love coding! #Python #coding #Life",
#     "Just learned #coding and lists in #PYTHON",
#     "#life is good but #coding is better",
#     "Ignore this #viral #FYP post"
# ]
# banned = {"#viral", "#fyp"}
tweets_data = [
    "Exploring the #Mountains and #hiking! #adventure #OUTDOORS",
    "Nothing beats #adventure and #Hiking in the summer. #nature",
    "Taking my #ADVENTURE to the next level with #Python and #Coding",
    "Why is #python so popular for #coding? #tech #LIFE",
    "Check out this #VIRAL video of #nature! #fyp #trending",
    "#Nature is healing. #hiking #LIFE #adventure",
    "Don't forget to follow for more #TECH and #coding tips! #viral"
]

banned_topics = {"#viral", "#fyp", "#trending"}

# Expected logic check:
# 1. #adventure: 4 times (Various casings)
# 2. #hiking: 3 times (Various casings)
# 3. #coding: 3 times
# 4. #nature: 3 times
# 5. #python: 2 times
# 6. #life: 2 times
# 7. #tech: 2 times
# 8. #mountains, #outdoors: 1 time

print(analyze_trends(tweets_data, banned_topics))
                    
def Social_Media_Analyzer(dataLikes):
    totalLikes = 0
    for datalike in dataLikes:
        totalLikes += datalike

    if totalLikes >=1000:
        status = "Viral Post"
    else:
        status = "Normal Engagement"

    print(f"Total Likes: {totalLikes}")
    print(f"Post Status: {status}")






dataLikes = [500,100,0,300,200,300,400,384]
Social_Media_Analyzer(dataLikes)
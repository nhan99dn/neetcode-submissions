from collections import defaultdict
class Twitter:

    def __init__(self):
        self.user_posts = defaultdict(list) # (ts, tweetId)
        self.user_follows = defaultdict(set)
        self.ts = 0

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.user_posts[userId].append((self.ts, tweetId))
        self.ts += 1

    def getNewsFeed(self, userId: int) -> List[int]:
        # get top 10 recent posts from current userId, and its followees'
        followees = list(self.user_follows[userId])
        posts = self.user_posts[userId][-10:]
        for uid in followees:
            posts.extend(self.user_posts[uid][-10:] if self.user_posts[uid] else [])
        # merge and then sort by ts
        posts.sort(key=lambda x: -x[0])
        return [x[1] for x in posts[:10]]

    def follow(self, followerId: int, followeeId: int) -> None:
        self.user_follows[followerId].add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        if followeeId in self.user_follows[followerId]:
            self.user_follows[followerId].remove(followeeId)

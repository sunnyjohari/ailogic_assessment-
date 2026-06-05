from collections import defaultdict

def grp_anagrams(strs):
    grps = defaultdict(list)

    for word in strs:
        cnt = [0] * 26

        for ch in word:
            cnt[ord(ch)-ord('a')] += 1

        grps[tuple(cnt)].append(word)
    
    return list(grps.values())

strs = ["eat","tea","tan","ate","nat","bat"]
print(grp_anagrams(strs))

strs = [""]
print(grp_anagrams(strs))
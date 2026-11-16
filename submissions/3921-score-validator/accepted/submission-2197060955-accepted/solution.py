class Solution:
    def scoreValidator(self, events: list[str]) -> list[int]:
        score = counter = 0
        for s in events:
            if s == 'W':
                counter += 1
                if counter == 10:
                    break
            elif s == 'WD' or s == 'NB':
                score += 1
            else:
                score += int(s)
        return [score, counter]

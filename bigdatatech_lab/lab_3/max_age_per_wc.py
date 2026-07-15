#!/usr/bin/env python3

from mrjob.job import MRJob
from mrjob.step import MRStep

class MaxAgePerWorkclass(MRJob):

    def mapper(self, _, line):
        data = line.split(", ")

        if len(data) >= 2:
            age = int(data[0].strip())
            workclass = data[1].strip()

            # key = (workclass, age)
            # value = 1
            yield (workclass, age), 1

    def reducer1(self, key, counts):
        workclass, age = key
        total_count = sum(counts)

        # key = workclass
        # value = (age, count)
        yield workclass, (age, total_count)

    def reducer2(self, workclass, age_count_pairs):
        max_age = None
        max_age_count = 0

        for age, count in age_count_pairs:
            if max_age is None or age > max_age:
                max_age = age
                max_age_count = count

        yield workclass, [max_age, max_age_count]

    def steps(self):
        return [
            MRStep(mapper=self.mapper, reducer=self.reducer1),
            MRStep(reducer=self.reducer2)
        ]

if __name__ == '__main__':
    MaxAgePerWorkclass.run()
#!/usr/bin/env python3

from mrjob.job import MRJob

class CountAge(MRJob):

    def mapper(self, _, line):
        data = line.split(", ")

        if len(data) >= 1 and data[0].strip().isdigit():
            age = data[0].strip()
            yield age, 1

    def reducer(self, age, counts):
        yield age, sum(counts)

if __name__ == '__main__':
    CountAge.run()

"""
强制 1 个 mapper 和 1 个 reducer：
python3 count_age.py adult.data -r hadoop \
--jobconf mapreduce.job.maps=1 \
--jobconf mapreduce.job.reduces=1

"""

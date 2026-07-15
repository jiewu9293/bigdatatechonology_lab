#!/usr/bin/env python3

from mrjob.job import MRJob

class AvgAge(MRJob):

    def mapper(self, _, line):
        data = line.split(", ")

        if len(data) >= 1:
            age = int(data[0].strip())
            yield None, age

    def reducer(self, _, ages):
        ages_list = list(ages)
        average_age = sum(ages_list) / len(ages_list)
        yield "average age:", average_age

if __name__ == '__main__':
    AvgAge.run()
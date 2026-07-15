#!/usr/bin/env python3

from mrjob.job import MRJob

class AvgAgePerWorkclass(MRJob):

    def mapper(self, _, line):
        data = line.split(", ")

        if len(data) >= 2:
            age = int(data[0].strip())
            workclass = data[1].strip()
            yield workclass, age

    def reducer(self, workclass, ages):
        ages_list = list(ages)
        average_age = sum(ages_list) / len(ages_list)
        yield workclass, average_age

if __name__ == '__main__':
    AvgAgePerWorkclass.run()
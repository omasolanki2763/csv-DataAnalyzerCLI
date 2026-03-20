import statistics
import os
# import kagglehub
import argparse
import csv
import collections
import matplotlib.pyplot as plt

mean = {}
median = {}
mode = {}
st_dev = {}
frequency = {}

for file in os.listdir('Missing') :
    os.remove('Missing/' + file)
for file in  os.listdir('Numerical') :
    os.remove('Numerical/' + file)
for file in  os.listdir('Categorial'):
    os.remove('Categorial/' + file)


# # Download latest version
# path = kagglehub.dataset_download("yasserh/titanic-dataset")
#
# print("Path to dataset files:", path)

# path :C:\Users\omsol\.cache\kagglehub\datasets\yasserh\titanic-dataset\versions\1

parser = argparse.ArgumentParser()
parser.add_argument("--file" ,help="path of the csv file that needs to analyzed" ,type=str , required=True)
parser.add_argument("--output" ,help="path of the file where output will be stored" ,type=str,required=True)
args = parser.parse_args()

# print(args.file)
# print(args.output)


file_path = args.file
output_path = args.output


data = collections.defaultdict(list)
with open(file_path, newline='') as csvfile:
    reader = csv.DictReader(csvfile)
    for row in reader:
        for col,val in row.items():
            data[col].append(val)


def is_numeric(s):
    try:
        float(s)
        return True
    except ValueError:
        return False


def find_frequency(x):
    categories = set(x)
    freq = {}
    for category in categories:
        count = x.count(category)
        freq[category] = count
    return freq

col_missing = collections.defaultdict(list)


for key in data.keys():
    count_missing = 0
    data_list = []
    for i in data[key]:
        if i == "":
            count_missing += 1
        else:
            data_list.append(i)
    col_missing[key].append(count_missing)
    col_missing[key].append((count_missing/len(data[key])) * 100)

    plt.figure(figsize=(10,10))
    plt.pie([len(data_list) , count_missing])
    plt.savefig(f'Missing/Column_{key}.png')

    data[key] = data_list

    result = all(is_numeric(val) for val in data[key])

    if result:
        data[key] = [float(val) for val in data[key]]
        # mean = sum(data[key]) / len(data[key])
        mean[key] = statistics.mean(data[key])
        median[key] = statistics.median(data[key])
        mode[key] = statistics.mode(data[key])
        try:
            st_dev[key] = statistics.stdev(data[key])
        except statistics.StatisticsError:
            st_dev[key] = 0

        plt.figure(figsize=(10,10))
        plt.hist(data[key], bins=50)
        plt.savefig(f'Numerical/Column_{key}.png')

    else:
        frequency[key] = find_frequency(data[key])


for key , val in frequency.items():
    plt.figure(figsize=(10,10))
    plt.bar(list(val.keys()), list(val.values()))
    plt.savefig(f'Categorial/Column_{key}.png')

with open(output_path, 'w', newline='') as fo:
    for key,val in data.items():
        if all(is_numeric(val) for val in data[key]):
            fo.write(f"mean: {mean[key]}")
            fo.write(f"median: {median[key]}")
            fo.write(f"mode: {mode[key]}")
            fo.write(f"Standard Deviation: {st_dev[key]}")
        else:
            fo.write(f"Frequency: {frequency[key]}")
        fo.write(f"Column Missing :{col_missing[key]}")


from Bio import SeqIO

from pathlib import Path 

from collections import namedtuple 

Fastq_Read = namedtupl('Fastq_Read',['id','seq','quality'])

def Fastq_parser(file_path):
    path=Path(file_path)
    if not path.exists():
        raise FileNotFoundError(f'this file is not fount in {file_path}')
    for record in SeqIO.parse(str(path),'fastq'):
         yield Fastq_Read(
            id=record.id,
            Seq= record.seq,
            quality=record.letter_annotation['phred_quality']
        )


def read_count(file_path):
    return sum(1 for _ in Fastq_parser(file_path))

def get_read_length(file_path):
    return [len(read.seq) for read in Fastq_parser(file_path)]

import sys
if 'name'=='main':
    if len(sys.argv)<2:
        print('usage: python parsing.py <file_path>')
        exit(1)
    file_path=sys.argv[1]
    print(f"Parsing:" {Path)(fq_path).name}")
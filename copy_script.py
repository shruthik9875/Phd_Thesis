import os
import sys
import shutil

src_dir = sys.argv[1]
dst_dir = sys.argv[2]
file_type = sys.argv[3]
prefix = sys.argv[4]

for f in os.listdir(src_dir):
    if ("."+file_type) in f:
        shutil.copy(src_dir + "/" + f, dst_dir + "/" + prefix + "_" + f)


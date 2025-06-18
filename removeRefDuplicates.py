titles_seen = dict()

newfile = open("./ref_thesis_cleanedup.bib", "w")

entry_ongoing = False
cur_entry = ""
num_outstanding_braces = 0

for line in open("./ref_thesis_bkup.bib"):
    if "@" in line:
        entry_ongoing = True
        cur_entry = ""
        num_outstanding_braces = 0

    if entry_ongoing:
        cur_entry = cur_entry + line

    for i in range(0, len(line)):
        if line[i] == '{':
            num_outstanding_braces = num_outstanding_braces + 1
        if line[i] == '}':
            num_outstanding_braces = num_outstanding_braces - 1

    if "title" in line and "booktitle" not in line:
        cur_title = line.split("{")[1].split("}")[0]
        if cur_title in titles_seen:
            entry_ongoing = False
            cur_entry = ""
        else:
            titles_seen[cur_title] = True

    if entry_ongoing and num_outstanding_braces == 0:
        newfile.write(cur_entry + "\n")

    if num_outstanding_braces == 0:
        entry_ongoing = False

newfile.close()

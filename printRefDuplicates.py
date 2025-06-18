titles_seen = dict()

lineno = 1
for line in open("./ref_thesis.bib"):

    if "title" in line and "booktitle" not in line:
        cur_title = line.split("{")[1].split("}")[0]
        if cur_title in titles_seen:
            print(cur_title + " : in line number " + str(lineno) + " : already seen")
        else:
            titles_seen[cur_title] = True

    lineno = lineno + 1

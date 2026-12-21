## git grep

**What it does (my own words):**

It used for search for word or statment in all of tracked files in the folders.

**When I would use it:**

 We use it to search for a word or a function name in the code or branch.

**What I ran:**
```bash
git grep Data 
git grep -n Data // Line number 
git grep -i Data // ignore uppercase or lowercase
...


## git blame

**What it does (my own words):**

it uses for know who make commit , when, commit hash and commit content.

**When I would use it:**

If there's like a big project that more than one person is working on and someone made a wrong commit, if you delete something in that commit it shows the author or their email, the date and time of the commit, the commit hash, and the content of the commit .

**What I ran:**
```bash
git blame "Data.py" // all of commits in this file 
git blame -L 10,20 "Data.py" // commits in range lines from line 10 to 20
git blame -L :load_data "Data.py" // commits that done in this function
...



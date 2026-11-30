git log --oneline -5
9c0e223 (HEAD -> master) docs: add final git learning reflection
484ac54 docs: explain git show command
2a04899 docs: add note about git diff
628503f docs: explain git project history
56b504e docs: add initial git journey story
Git Diff
git diff HEAD~1 HEAD

Output:

diff --git a/week-01/day-4/story.txt b/week-01/day-4/story.txt
index ff3983a..44a5f43 100644
--- a/week-01/day-4/story.txt
+++ b/week-01/day-4/story.txt
@@ -6,3 +6,4 @@ I am getting better at using Git every day.
 Git helps me understand the history of my project.
 I use git diff to see what has changed in my files.
 I learned that git show displays the details of a commit.
+I am building good habits by practicing Git every day.
Git Show
git show HEAD
commit 9c0e22320af3986540578fcf5dfc47a18754da26 (HEAD -> master)
Author: parmis <parmiss789best@gmail.com>
Date:   Mon Nov 30 19:39:51 2026 +0330

    docs: add final git learning reflection

diff --git a/week-01/day-4/story.txt b/week-01/day-4/story.txt
index ff3983a..44a5f43 100644
--- a/week-01/day-4/story.txt
+++ b/week-01/day-4/story.txt
@@ -6,3 +6,4 @@ I am getting better at using Git every day.
 Git helps me understand the history of my project.
 I use git diff to see what has changed in my files.
 I learned that git show displays the details of a commit.
+I am building good habits by practicing Git every day.

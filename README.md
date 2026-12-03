# Ex03 Time Table
## Date:27/11/2026

## AIM
To write a html webpage page to display your slot timetable.

## ALGORITHM
### STEP 1
Create a Django-admin Interface.

### STEP 2
Create a static folder and inert HTML code.

### STEP 3
Create a simple table using ```<table>``` tag in html.

### STEP 4
Add header row using ```<th>``` tag.

### STEP 5
Add your timetable using ```<td>``` tag.

### STEP 6
Execute the program using runserver command.

## PROGRAM
```html
<!DOCTYPE html>
<html>
<head>
<title>SLOT TIME TABLE</title>
<style>
body{font-family:Arial;text-align:center}
table{margin:auto;border-collapse:collapse;width:95%}
th,td{border:1px solid black;padding:8px;font-size:14px}
th{background:yellow}
td{background:#00FFFF}
.header{display:flex;justify-content:center;align-items:center;gap:20px}
h1{color:#0b2a6b;margin:0}
.red{color:red}
.blue{background:#0b2a6b;color:white;padding:8px;font-size:22px;font-weight:bold}
</style>
</head>
<body>

<div class="header">

<img src="/static/logo.png" style="width:350px; display:block; margin:0 auto;">
</div>

<h2>SLOT TIME TABLE - III YEAR / V SEM</h2>
<p><b>Dept: CSE | Academic Year: 2025-2026</b></p>

<table>
<tr>
<th>Day / Slot</th><th>1<br>9.00-9.50</th><th>2<br>9.50-10.40</th><th>3<br>11.00-11.50</th><th>4<br>11.50-12.40</th><th>5<br>1.30-2.20</th><th>6<br>2.20-3.10</th>
</tr>
<tr><td><b>MONDAY</b></td><td>19AI414 - Web App Dev</td><td>19AI414 - Web App Dev</td><td>19CS401 - DBMS</td><td>19CS401 - DBMS</td><td>19AI415 - ML</td><td>19AI415 - ML</td></tr>
<tr><td><b>TUESDAY</b></td><td>19CS401 - DBMS</td><td>19CS401 - DBMS</td><td>19AI414 - Web App Dev</td><td>19AI414 - Web App Dev</td><td>19CS402 - CN</td><td>19CS402 - CN</td></tr>
<tr><td><b>WEDNESDAY</b></td><td>19AI415 - ML</td><td>19AI415 - ML</td><td>19CS402 - CN</td><td>19CS402 - CN</td><td>19AI414 - LAB</td><td>19AI414 - LAB</td></tr>
<tr><td><b>THURSDAY</b></td><td>19CS402 - CN</td><td>19CS402 - CN</td><td>19AI415 - ML</td><td>19AI415 - ML</td><td>19CS401 - LAB</td><td>19CS401 - LAB</td></tr>
<tr><td><b>FRIDAY</b></td><td>19AI414 - Web App Dev</td><td>19CS401 - DBMS</td><td>19CS402 - CN</td><td>19AI415 - ML</td><td>LIBRARY</td><td>MENTORING</td></tr>
</table>

<br>
<table style="width:80%">
<tr><th>S.No</th><th>Subject Code</th><th>Subject Name</th></tr>
<tr><td>1</td><td>19AI414</td><td>Fundamentals of Web Application Development</td></tr>
<tr><td>2</td><td>19CS401</td><td>Database Management Systems</td></tr>
<tr><td>3</td><td>19CS402</td><td>Computer Networks</td></tr>
<tr><td>4</td><td>19AI415</td><td>Machine Learning</td></tr>
</table>

</body>
</html>
```

## OUTPUT
![output](image.png)

## RESULT
The program for creating slot timetable using basic HTML tags is executed successfully.

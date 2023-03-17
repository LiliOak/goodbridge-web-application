# Licensing

```
Copyright (c) 2023 Iliyan Kalphov, Gary Allan, Matas Remeika,
                    Elisabet Tammjarv, Ruberwa Kabishi, Andriy Garbovskyy
Licensed under the CC Attribution 4.0 International License.
See LICENSE file in the project root for license information.
```

# Goodbridge setup

## Prerequisites

### To run the application, there are three services that need to be installed
 1. Python - it can be installed from [here](https://www.python.org/downloads/)
 2. Node.js and NPM - it can be installed from [here](https://nodejs.org/en/download/)
 3. MySQL Server 8.0 - it can be installed from [here](https://dev.mysql.com/downloads/mysql/)


## Instructions for set up

1. Install all the required services by following the steps in **Prerequisites** instructions
2. Navigate to `goodbridge` folder and run this command which installs all Django dependancies:
```
pip install -r requirements.txt 
```
3. Set up the MySQL database by following the steps in **MySQL** instructions - excluding points 4. and 9.
4. Navigate to `client` folder and run this command which installs all Vue.js dependancies:
```
npm install
```
5. After everything has been installed, you will need to populated the database by running:
```
python populate_goodbridge.py
```
6. After the database has been migrated i.e., `python manage.py migrate` has been run and it is populated, you will need to create a superuser for the database from the `goodbridge` directory:
```
python manage.py createsuperuser
```
and enter email and password that will be used to have access to the database.
7. If everything is run successful until now, then all is left is to start the two servers. Run the django REST application by running this command in the `goodbridge` folder:
```
python manage.py runserver
```
And then the Vue.js client server in the `client` folder:
```
npm run serve
```
8. **Reset MySQL** instructions go through the steps needed to reset the database if it is needed.


## MySQL

1. Make sure to install MySQL Server with version>=8.0.
2. Check if MySQL has been added to your PATH variables. If it is not, you will need to add it. **Please let me know if you need any help with this!**
3. Open a python command prompt window, create an environment, enter the environment by typing `conda activate [name of environment]` and go to the **goodbride** folder where the *requirements.txt* file is located.
4. Run the following command to install all the packages needed:
```
pip install -r requirements.txt
```
5. Try running the server with `python manage.py runserver`.
6. If all is good, you will need to create a database using the mysql client.
- check if mysql is installed correctly by typing in `mysql --version`
- enter the mysql client by typing in `mysql -u root -p`. This will prompt you to enter your password which is set during mysql installation.
- then create a database:
```
create database goodbridge;
```
- you can check the databases with `show databases;`

7. Now create a file `my.cnf` in the root directory of the project i.e. `sh04-main` and add the following code:
```
[client]
database = goodbridge
user = root
password = [your mysql password]
default-character-set = utf8
```
- writing your mysql password in the password field
8. Then run `python manage.py migrate`, this should create the initial database. Typing in `use goodbridge;` in the mysql client.
9. Then we need to make the app migrations by running `python manage.py makemigrations goodbridgeapp` and run the migrations one more time.

<br />

## Reset MySQL
    
1. Open Windows Command Prompt by typing "cmd" in the Start menu.
2. Open mysql client by typing `mysql -u root -p` and then your password.
3. Check existing databases by typing `show databases;`. `goodbridge` should be present.
4. To drop `goodbridge`, type in
```
drop database goodbridge;
```
5. Check existing databases once more to make sure the `goodbridge` is deleted.
6. Then create the new database
```
create database goodbridge;
```
7. Check if `goodbridge` is present again.
8. Open your application terminal and run:
```
python manage.py makemigrations goodbridgeapp
python manage.py migrate
```

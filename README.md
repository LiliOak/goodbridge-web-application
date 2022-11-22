# Set up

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

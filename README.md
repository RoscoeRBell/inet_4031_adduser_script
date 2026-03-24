# inet_4031_adduser_script

## Program Description
This Python script automates the creation of Linux user accounts by reading user information from an input file through standard input. It can also assign users to one or more groups based on the final field in each input line.

## Input Format
Each input line must contain 5 colon-separated fields in this order:

`username:password:last_name:first_name:groups`

The groups field may contain:
- a single group name
- multiple groups separated by commas
- `-` to indicate no additional group assignment

Lines beginning with `#` are skipped.
Lines that do not contain exactly 5 fields are also skipped.

## Program Operation
1. Make the script executable:
   `chmod +x create-users.py`
2. Run the script with input redirection:
   `sudo ./create-users.py < create-users.input`

## Example
`user06:pass06:Last06:First06:group01,group02`

This would create the user `user06`, set the password, and assign the user to `group01` and `group02`.

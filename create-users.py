#!/usr/bin/python3

# INET4031
# Roscoe Bell
# 3/23/2026
# 3/23/2026


# os is used to run Linux system commands from inside the script.
# re is used for pattern matching, here to detect commented lines.
# sys is used to read input line by line from createusers.input
import os
import re
impoort sys

def main():
    for line in sys.stdin:

        # Checks whether the line starts with #, which means the line is commented out and should be skipped instead of processed.
        match = re.match("^#",line)

	# Remove extra whitespace and split the line into its 5 colon-separated fields.
        fields = line.strip().split(':')

        # Skip the line if it is commented out or if it does not contain exactly 5 fields.
        if match or len(fields) != 5:
            continue

        # Store the username and password, then build the gecos value used for the full name/comment field in the Linux passwd account entry.
        username = fields[0]
        password = fields[1]
        gecos = "%s %s,,," % (fields[3],fields[2])

        # Split the final field into a list of groups, since multiple groups are stored as comma-separated values in the input file.
        groups = fields[4].split(',')

        # Prints a status message so the user can see which account is being processed.
        print("==> Creating account for %s..." % (username))
        # Builds the adduser command that will create the account with a disabled password first, while also setting the gecos full-name field.
        cmd = "/usr/sbin/adduser --disabled-password --gecos '%s' %s" % (gecos,username)

        # For a dry run, leave these commented so the script only shows what it would do without actually creating accounts on the system.
        #print(cmd)
        #os.system(cmd)

	# Print a status message so the user knows the next step is setting the password.
        print("==> Setting the password for %s..." % (username))

	# Builds the command that sends the password twice into passwd so the user's account password can be set automatically.
        cmd = "/bin/echo -ne '%s\n%s' | /usr/bin/sudo /usr/bin/passwd %s" % (password,password,username)

	# For a dry run, leave these commented so the script does not actually change any account passwords yet.
        #print(cmd)
        #os.system(cmd)

        for group in groups:
            #REPLACE THIS COMMENT with one that answers "What is this IF statement looking for and why? If group !='-' what happens?"
            # A dash means no group assignment is needed. Any other value is treated as a real group name and the user is added to it once comments are removed.
            if group != '-':
                print("==> Assigning %s to the %s group..." % (username,group))
                cmd = "/usr/sbin/adduser %s %s" % (username,group)
                #print(cmd)
                #os.system(cmd)

if __name__ == '__main__':
    main()

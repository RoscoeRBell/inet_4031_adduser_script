#!/usr/bin/python3

# INET4031
# Roscoe Bell
# 3/23/2026
# 3/23/2026


# os is used to run Linux system commands from inside the script.
# re is used for pattern matching, here to detect commented lines.
# sys is used to read the redirected input file line by line from standard input.
import os
import re
import sys

def main():
    # Read the dry-run choice from the keyboard through /dev/tty because standard input is being used for the redirected create-users.input file.
    with open("/dev/tty", "r") as tty:
        print("Run in dry-run mode? (Y/N): ", end="", flush=True)
        dry_run_input = tty.readline().strip().upper()
    # Store True if the user chose Y. In dry-run mode, commands are printed instead of executed so the script can be tested safely.
    dry_run = dry_run_input == "Y"

    # Read and process each user record from the redirected input file.
    for line in sys.stdin:

        # Checks whether the line starts with #, which means the line is commented out and should be skipped instead of processed.
        match = re.match("^#",line)

        # Remove extra whitespace and split the line into its 5 colon-separated fields.
        fields = line.strip().split(':')

        # In dry-run mode, show why a line is skipped. In normal mode, skip bad lines silently so only valid account data is processed.
        if match:
            if dry_run:
                print("DEBUG: Skipping commented line: %s" % line.strip())
            continue

        if len(fields) != 5:
            if dry_run:
                print("ERROR: Line ignored (invalid field count): %s" % line.strip())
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

        # In dry-run mode, print the adduser command without running it. In normal mode, execute the command to create the user account.
        if dry_run:
            print("DRY RUN:", cmd)
        else:
            os.system(cmd)

        # Print a status message so the user knows the next step is setting the password.
        print("==> Setting the password for %s..." % (username))

        # Builds the command that sends the password twice into passwd so the user's account password can be set automatically.
        cmd = "/bin/echo -ne '%s\n%s' | /usr/bin/sudo /usr/bin/passwd %s" % (password,password,username)

        # In dry-run mode, print the adduser command without running it. In normal mode, execute the command to create the user account.
        if dry_run:
            print("DRY RUN:", cmd)
        else:
            os.system(cmd)

        # Process each group listed in the input file. If the group field is "-", no extra group assignment is performed for that user.
        for group in groups:
            # A dash means no group assignment is needed. Any other value is treated as a real group name and the user is added to it once comments are removed.
            if group != '-':
                cmd = "/usr/sbin/adduser %s %s" % (username,group)
                if dry_run:
                    print("DRY RUN:", cmd)
                else:
                    os.system(cmd)

if __name__ == '__main__':
    main()

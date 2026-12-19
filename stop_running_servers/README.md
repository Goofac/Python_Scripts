# Start stopped Dev Servers
## Summary
This Python automation script scans the AWS instances for running development servers and stop them to save cost at night. <br>
Throughout the process stages from scanning AWS, filtering and stopping the servers and waiting for them to reach desired state. <br>
The script displays a message to the user to let them know wether the action was successful or not.<br>
It also notifies the user if no stopped dev servers were found.<br>
This script can also be run with a cron job so the user don't have to manully run the script everytime.
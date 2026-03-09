#!/bin/bash
API_KEY="sk-edc40728f4b446b18e97fb7f7586ce07"

echo "Checking User Balance..."
curl -s https://api.deepseek.com/user/balance   -H "Authorization: Bearer sk-edc40728f4b446b18e97fb7f7586ce07"   -H "Accept: application/json"


import csv
import requests
import os
from bs4 import BeautifulSoup

url= 'https://realpython.github.io/fake-jobs/'
response = requests.get(url)
soup = BeautifulSoup(response.text, 'lxml')
jobs = soup.find_all('div', class_ = 'card-content')
with open("jobslist.csv", "w", newline="", encoding="utf-8") as file:
    csv_writer = csv.writer(file, delimiter=";")
    csv_writer.writerow(["Job Title", "Company Name", "Job Location", "Job URL"])

    for job in jobs:
        job_title = job.find('h2', class_ = 'title is-5').text
        company_name = job.find('h3', class_ = 'subtitle is-6 company').text
        location = job.find_next("div", class_="content")
        job_location = location.find('p', class_ = 'location').text.strip()
        url = job.find_all("a", class_= 'card-footer-item')

        selectlink = ""

        for link in url:
            if "Apply" in link.text:
                selectlink = link["href"]
                break

        csv_writer.writerow([job_title, company_name, job_location, selectlink])

print("csv file created successfully")
print(os.getcwd())
Ensure you have the following downloaded before running:
-Node.js
-Docker
-Requirements in /inventory-management/requirements.txt

To build a Docker image:
-go to /inventory-management
-run the following command in powershell: docker build -t cisc327-a4 .
To run the Docker image:
-go to /inventory-management
-run the following command in powershell: docker run --rm -p 5000:5000
-close the docker by pressing Ctrl and C at the same time in the terminal running it

To run e2e tests:
-go to /inventory-management
-run the following command in powershell:  python -m pytest tests/e2e -v --headed

Note that:
-the application opens a local server on port 5000.
-in-memory data does not persist after the container is terminated

☁️ Smart Cloud Cost Optimization & Migration Advisor

Smart Cloud Cost Optimization & Migration Advisor is a Flask-based web application designed to provide intelligent cost optimization advice for cloud compute resources (EC2-like instances). The system acts as a decision-support tool that helps users choose cost-efficient cloud configurations before deployment.

Cloud pricing models can be complex and difficult to understand, especially for students and startups. This project simplifies decision-making by analyzing user-defined infrastructure requirements and generating structured recommendations using predefined pricing logic and machine learning predictions.

⚠️ This application does not connect to live cloud billing APIs. It works as an advisory system that estimates compute costs and suggests optimized alternatives based on user inputs.

---

## 🚀 Features

🔹 **Advice Mode**
Users enter infrastructure requirements such as CPU, memory, storage, usage hours, region, and pricing preferences.
The ML model predicts:

* Optimal cloud provider
* Instance type
* Region
* Pricing plan
* Estimated monthly cost

🔹 **Compare Mode**
Users manually select provider, instance, region, and pricing plan.
The system evaluates the selection and checks whether a cheaper valid alternative exists, displaying potential savings and cost differences.

📊 Includes cost estimation and basic forecasting logic for better decision-making.

---

## 🛠 Tech Stack

* Backend: Python, Flask
* Machine Learning: Scikit-learn
* Frontend: HTML, CSS, JavaScript
* Data Handling: Pandas with CSV-based pricing logic
* Deployment: Docker

---

## ⚙️ How to Run the Project

1. Clone the repository
   git clone [https://github.com/Kruthika1002/cloud-cost-optimizer.git](https://github.com/Kruthika1002/cloud-cost-optimizer.git)
   cd cloud-cost-optimizer

2. Create and activate a virtual environment
   python -m venv venv
   venv\Scripts\activate  (Windows)

3. Install dependencies
   pip install -r requirements.txt

4. Run the application
   python app.py

Open in browser:
[http://127.0.0.1:5000](http://127.0.0.1:5000)

You can also build and run the project using Docker 🐳

---

## 🎯 Learning Outcomes

* Cloud cost modeling concepts
* Backend development using Flask
* ML integration in web applications
* Pricing logic design
* Containerized deployment with Docker

---

## 👩‍💻 Author

**Kruthika S**
B.Tech Computer Science Engineering
GitHub: [https://github.com/Kruthika1002](https://github.com/Kruthika1002)
LinkedIn: [https://www.linkedin.com/in/kruthika-s-7651172a8/](https://www.linkedin.com/in/kruthika-s-7651172a8/)

---
<img width="900" height="1231" alt="image" src="https://github.com/user-attachments/assets/8d536dff-d950-4e30-ba90-d214ae3542e4" />

<img width="900" height="1156" alt="image" src="https://github.com/user-attachments/assets/4e582993-c7e4-42e3-a2b4-97d615722c1b" />

<img width="500" height="710" alt="image" src="https://github.com/user-attachments/assets/63299132-2fa7-44e4-a5bd-0239d79a7172" />

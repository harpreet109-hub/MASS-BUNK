# Campus Attendance Coordinator & Optimization Utility

This project provides tools to optimize academic schedules and coordinate group study sessions effectively. It includes a web-based calculator for attendance planning and a Python utility for validating timetables.

## 1. Web Application (Next.js)

### Project Structure
- **Frontend**: Next.js 14 (App Router)
- **Styling**: Tailwind CSS (Mobile First)
- **Logic**: Custom Attendance Algorithm

### Setup
1.  Navigate to the project directory:
    ```bash
    cd bunk-coordinator
    ```
2.  Install dependencies:
    ```bash
    npm install
    ```
3.  Run the development server:
    ```bash
    npm run dev
    ```
4.  Open [http://localhost:3000](http://localhost:3000) in your browser.

### Features
- **Attendance Optimizer**: Calculate permissible leaves based on a target percentage (default 75%).
- **Visual Feedback**: Real-time progress bar indicating safe margin.
- **Group Coordination**: Placeholder for future "Room" features.

## 2. Timetable Validator (Python)

A utility script to parse class schedules from PDF files and extract session counts.

### Setup
1.  Install Python dependencies:
    ```bash
    python -m pip install -r requirements.txt
    ```

### Usage
Run the validator with your timetable PDF:
```bash
python validator.py path/to/timetable.pdf
```

It will output the estimated weekly session counts for each subject, helping you input accurate data into the web calculator.

## 3. System Design
See `../system_design.md` for the architectural overview and algorithm details.

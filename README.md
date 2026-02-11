# Robot Control System for Window Automation (Fuzzy Logic)

This repository contains a **Fuzzy Logic Control System** for automating window curtains based on **Time**, **Humidity**, and **Temperature**.

## Contents

*   `app.py`: An interactive web application built with **Streamlit**.
*   `Robot Control System of Window Automation with Fuzzy Logic.ipynb`: The original Jupyter Notebook with the logic implementation.
*   `requirements.txt`: List of Python dependencies.

## How to Run the App

1.  **Install Dependencies:**
    Make sure you have Python installed, then run:
    ```bash
    pip install -r requirements.txt
    ```

2.  **Run the Streamlit App:**
    Execute the following command in your terminal:
    ```bash
    streamlit run app.py
    ```

3.  **Use the App:**
    *   A new tab will open in your web browser (usually at `http://localhost:8501`).
    *   Use the **sliders in the sidebar** to adjust the Time, Humidity, and Temperature.
    *   Observe the real-time **Fuzzification** graphs, the **Inference** results, and the final **Defuzzification** decision (Open/Close) displayed on the main page.

## Logic Overview

The system uses Mamdani Fuzzy Inference with the following parameters:

*   **Inputs**:
    *   **Waktu (Time)**: 0-24 hours (Sets: Subuh, Pagi, Siang, Sore, Malam)
    *   **Kelembaban (Humidity)**: 0-100% (Sets: Kering, Normal, Lembab)
    *   **Suhu (Temperature)**: -10 to 50°C (Sets: Dingin, Normal, Hangat, Panas)
*   **Output**:
    *   **Kondisi (Window State)**: 0-100 (Sets: Tutup/Close, Buka/Open)
*   **Method**:
    *   **Implication**: Min
    *   **Aggregation**: Max
    *   **Defuzzification**: Centroid (Center of Gravity)

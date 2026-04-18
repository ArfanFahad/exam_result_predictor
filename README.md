# Student Result Prediction using Study Time

## Project Goal

The goal of this project is to build a simple Machine Learning model that predicts a student's exam result based on how many hours they study.

We will use a CSV dataset containing study time and exam results, then train a model that learns the relationship between study time and performance.

This project is only for understanding how machine recognized patters, that's it.

## Problem Statement

Can we predict a student's exam score based only on the number of hours they study?

Example:

| Study Hours | Exam Score |
| ----------- | ---------- |
| 1           | 40         |
| 2           | 50         |
| 3           | 65         |
| 5           | 80         |

We want the computer to learn this pattern automatically.

## Project Type

Supervised Machine Learning  
Regression problem (predicting a number)

## Input

CSV file containing:

study_hours, exam_score

Example:

1,40  
2,50  
3,65

---

## Output

Predicted exam score for a given study time.

Example:

Input: 4 hours study  
Output: predicted score = 72

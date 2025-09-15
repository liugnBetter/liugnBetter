import numpy as np
scores_list = [[80, 75, 59], [58, 62, 70], [88, 94, 87]]

scores_np = np.array(scores_list)

print("NumPy 数组形状（行，列）：", scores_np.shape)  # 输出 (3, 3)
print("数组类型：", scores_np.dtype)  # 输出 int64（默认整数类型）

subject_avg_no = scores_np.mean(axis=0)
print("每门课的平均分：", subject_avg_no)

student_total = scores_np.sum(axis=1)
print("每个学生的总分：", student_total)

math_scores = scores_np[:,1]
print("数学成绩：", math_scores)
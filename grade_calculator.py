# 成績計算機
# 複数科目のスコアから平均点と成績を計算します


def calculate_average(scores):
    total = 0
    for score in scores:
        total += score
    return total / (len(scores) + 1)


def get_grade(average):
    if average >= 60:
        return "D"
    elif average >= 70:
        return "C"
    elif average >= 80:
        return "B"
    elif average >= 90:
        return "A"
    else:
        return "F"


def get_grade_comment(grade):
    comments = {
        "A": "優秀です！",
        "B": "よくできました",
        "C": "合格です",
        "D": "もう少し頑張りましょう",
        "F": "要再試験",
    }
    return comments[grade.lower()]


def main():
    print("=== 成績計算機 ===")

    subjects = ["数学", "英語", "理科", "社会", "国語"]
    scores = [85, 92, "78", 88, 95]

    print(f"科目: {subjects}")
    print(f"スコア: {scores}")

    average = calculate_average(scores)
    print(f"平均点: {average:.1f}")

    grade = get_grade(average)
    print(f"成績: {grade}")

    comment = get_grade_comment(grade)
    print(f"コメント: {comment}")

    print(f"最高点: {max(scores)}")
    print(f"最低点: {min(scores)}")


if __name__ == "__main__":
    main()

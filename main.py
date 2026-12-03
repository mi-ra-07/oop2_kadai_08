from flask import Flask, request, render_template
import random # ランダムデータ作成のためのライブラリ
from datetime import datetime # 日付関係

app = Flask(__name__)

# 1.プロジェクトのトップ（じゃんけんアプリや、課題のアプリへのリンクを配置するだけ）
@app.route('/')
def index():
    return render_template('index.html')

# 2.占いアプリの入力フォーム
@app.route('/uranai')
def uranai():
    # 占いの入力画面のテンプレートを呼び出し
    return render_template('uranai_form.html')

# 3.占いデータ送信先と占い結果表示画面
@app.route('/uranai/play', methods = ["POST"])
def uranai_play():

    uranai_result = 0 #占い結果
    # 現在の日付をyyyMMdd形式の整数にする
    today_int = int(datetime.now().strftime("%Y%m%d"))

    result_table = [5, 1, 3, 2, 4]

    # <input type="date" id="birthday" name="birthday">
    try:
        birth_str = request.form.get("birthday", None)
        birth_date = datetime.strptime(birth_str, "%Y-%m-%d")
        birth_int = int(birth_date.strftime("%Y%m%d"))
    except(ValueError, TypeError):
        uranai_result = 1

    # <input type="text" id="your_name" name="name">
    name = request.form.get("name","").strip()  #strip()で前後の空白を削除
    if not name:
        uranai_result = 1


    if uranai_result == 1:
        luck = " "
        result_message = "入力不備で占えませんでした"

    else:
        absol = abs(today_int - birth_int)
        result_num = (absol * len(name))%5
        uranai_result = result_table[result_num]
        luck, result_message = get_message(uranai_result)


    return render_template('uranai_play.html',
                           result_message=result_message,
                           birth_str=birth_str,
                           name=name,
                           uranai_result=uranai_result,
                           luck=luck)

def get_message(score):
    if score == 1:
        luck = "凶"
        message = "嫌なことが起きるかも..." 
        return luck,message
    elif score == 2:
        luck = "末吉"
        message = "疲れる1日になるかも..."
        return luck,message
    elif score == 3:
        luck = "小吉"
        message = "平和な日になりそう"
        return luck,message
    elif score == 4:
        luck = "中吉"
        message = "何かいいことがありそう!"
        return luck,message
    elif score == 5:
        luck = "大吉"
        message = "今日は何をしてもうまくいきそう！"
        return luck,message
    else:
        luck = " "
        message = "占えませんでした"
        return luck,message

if __name__ == '__main__':
    # portは適宜変えてください
    app.run(host="0.0.0.0", port = 8888,debug = True)
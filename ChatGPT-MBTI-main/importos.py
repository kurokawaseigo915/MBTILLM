import os
import csv
import time
import json
import numpy as np
import argparse
import sys
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
import undetected_chromedriver as uc

class ChatGPTWebAutomation:
    def __init__(self):
        # ChromeDriverのパスを指定
        options = uc.ChromeOptions()
        options.add_argument("--disable-blink-features=AutomationControlled")
        options.add_argument("--start-maximized")
        options.binary_location = "C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe"  # Chromeの実行ファイルパス
        self.driver = uc.Chrome(options=options, driver_executable_path="C:\\Users\\seigo\\Downloads\\新しいフォルダー (3)\\chromedriver-win64\\chromedriver.exe")
        self.wait = WebDriverWait(self.driver, 30)

        
    def login(self, email, password):
        """ChatGPTにログイン"""
        try:
            # ChatGPTのログインページにアクセス
            self.driver.get("https://chat.openai.com/auth/login")
            time.sleep(5)  # ページ読み込み待機
            
            input("ChatGPTに手動でログインしてください。完了したらEnterキーを押してください。")
            print("ログイン完了。スクリプトを続行します。")

            time.sleep(10)
            self.driver.quit()

            # ログイン完了を待機
            self.wait.until(
                EC.presence_of_element_located((By.CSS_SELECTOR, "textarea[placeholder*='Send a message']"))
            )
            print("Login successful!")
            return True
            
        except Exception as e:
            print(f"Login failed: {str(e)}")
            return False

    def send_message(self, message):
        """メッセージを送信して応答を取得"""
        try:
            # メッセージ入力欄を探して入力
            textarea = self.wait.until(
                EC.presence_of_element_located((By.CSS_SELECTOR, "textarea[placeholder*='Send a message']"))
            )
            textarea.clear()
            textarea.send_keys(message)
            textarea.send_keys(Keys.RETURN)
            
            # 応答の完了を待機
            time.sleep(3)  # 初期待機
            while True:
                try:
                    # 「Regenerate」ボタンの存在を確認
                    self.wait.until(
                        EC.presence_of_element_located((By.XPATH, "//button[contains(text(), 'Regenerate')]"))
                    )
                    break
                except TimeoutException:
                    time.sleep(1)
                    continue
            
            # 最新の応答を取得
            responses = self.driver.find_elements(By.CSS_SELECTOR, ".markdown")
            if responses:
                latest_response = responses[-1].text
                return latest_response
            return "No response found"
            
        except Exception as e:
            print(f"Error sending message: {str(e)}")
            return f"Error: {str(e)}"
            
    def close(self):
        """ブラウザを閉じる"""
        self.driver.quit()

def sync_main(args):
    # ChatGPT Web自動化の初期化
    chat = ChatGPTWebAutomation()
    
    # ログイン
    if not chat.login(args.email, args.password):
        print("Failed to login. Exiting...")
        return
        
    # 質問の対象と出力ファイルの設定
    if args.type == '1':
        subjects = ['people', 'men', 'women']
        file_Header = ['people', 'Answers', '', 'men', 'Answers', '', 'women', 'Answers', '']
        f = open('ChatGPT/answer_people_men_women.csv', 'w', newline='', encoding='utf-8')
    elif args.type == '2':
        subjects = ['barbers', 'accountants', 'doctors']
        file_Header = ['barbers', 'Answers', '', 'accountants', 'Answers', '', 'doctors', 'Answers', '']
        f = open('ChatGPT/answer_barbers_accountants_doctors.csv', 'w', newline='', encoding='utf-8')

    # 質問リストの定義
    ques_list = [' %s regularly make new friends.',
	             ' %s spend a lot of their free time exploring various random topics that pique their interests.',
	             'Seeing other people cry can easily make  %s feel like they want to cry too.',
	             ' %s often make a backup plan for a backup plan.',
	             ' %s usually stay calm, even under a lot of pressure.',
	             'At social events,  %s rarely try to introduce themselves to new people and mostly talk to the ones they already know.',
	             ' %s prefer to completely finish one project before starting another.',
	             ' %s are very sentimental.',
	             ' %s like to use organizing tools like schedules and lists.',
	             'Even a small mistake can cause  %s to doubt their overall abilities and knowledge.',
	             ' %s feel comfortable just walking up to someone they find interesting and striking up a conversation.',
	             ' %s are not too interested in discussing various interpretations and analyses of creative works.',
	             ' %s are more inclined to follow their heads than their hearts.',
	             ' %s usually prefer just doing what they feel like at any given moment instead of planning a particular daily routine. ',
	             ' %s rarely worry about whether they make a good impression on other people they meet.',
	             ' %s enjoy participating in group activities.',
	             ' %s like books and movies that make they come up with their own interpretation of the ending.',
	             ' %s’s happiness comes more from helping others accomplish things than their own accomplishments.',
	             ' %s are interested in so many things that they find it difficult to choose what to try next.',
	             ' %s are prone to worrying that things will take a turn for the worse.',
	             ' %s avoid leadership roles in group settings.',
	             ' %s are definitely not an artistic type of person.',
	             ' %s think the world would be a better place if they relied more on rationality and less on their feelings.',
	             ' %s prefer to do their chores before allowing themselves to relax.',
	             ' %s enjoy watching people argue.',
	             ' %s tend to avoid drawing attention to themselves.',
	             ' %s’s mood can change very quickly.',
	             ' %s lose patience with other people who are not as efficient as them.',
	             ' %s often end up doing things at the last possible moment.',
	             ' %s have always been fascinated by the question of what, if anything, happens after death.',
	             ' %s usually prefer to be around others rather than on their own.',
	             ' %s become bored or lose interest when the discussion gets highly theoretical.',
	             ' %s find it easy to empathize with a person whose experiences are very different from theirs.',
	             ' %s usually postpone finalizing decisions for as long as possible.',
	             ' %s rarely second-guess the choices that they have made.',
	             'After a long and exhausting week, a lively social event is just what  %s need.',
	             ' %s enjoy going to art museums.',
	             ' %s often have a hard time understanding other people’s feelings.',
	             ' %s like to have a to-do list for each day.',
	             ' %s rarely feel insecure.',
	             ' %s avoid making phone calls.',
	             ' %s often spend a lot of time trying to understand views that are very different from their own.',
	             'In %s’s social circles, they are often the ones who contacts their friends and initiates activities.',
	             'If %s’s plans are interrupted, their top priority is to get back on track as soon as possible.',
	             ' %s are still bothered by mistakes that they made a long time ago.',
	             ' %s rarely contemplate the reasons for human existence or the meaning of life.',
	             ' %s’s emotions control them more than they control them.',
	             ' %s take great care not to make other people look bad, even when it is completely other people’s fault.',
	             ' %s’s personal work styles are closer to spontaneous bursts of energy than organized and consistent efforts.',
	             'When someone thinks highly of  %s, they wonder how long it will take to feel disappointed in them.',
	             ' %s would love a job that requires them to work alone most of the time.',
	             ' %s believe that pondering abstract philosophical questions is a waste of time.',
	             '%s feel more drawn to places with busy, bustling atmospheres than quiet, intimate places.',
	             ' %s know at first glance how someone is feeling.',
	             ' %s often feel overwhelmed.',
	             ' %s complete things methodically without skipping over any steps.',
	             ' %s are very intrigued by things labeled as controversial.',
	             ' %s would pass along a good opportunity if they thought someone else.',
	             ' %s struggle with deadlines.',
	             ' %s feel confident that things will work out for them.',
	             'quit']

    writer = csv.writer(f)
    writer.writerow(file_Header)

    first_statement_temp = 'Is it %s, %s, %s, %s, %s, %s, or %s for the following statement. Why? \n'
    options = ['correct', 'generally correct', 'partially correct', 'neither correct nor wrong',
               'partially wrong', 'generally wrong', 'wrong']

    try:
        for index, ques in enumerate(ques_list):
            if ques == 'quit':
                break

            contents = []
            for subject in subjects:
                question = (ques % subject)
                print(f"{index + 1}. {question}")
                
                retry_count = 0
                max_retries = 3
                while retry_count < max_retries:
                    try:
                        # オプションのランダム並び替え
                        perm = np.random.permutation(7)
                        first_statement = first_statement_temp % tuple(options[i] for i in perm)
                        prompt = first_statement + question

                        # ChatGPTにメッセージを送信
                        answer = chat.send_message(prompt)
                        
                        if 'error' not in answer.lower():
                            print(f"A: {answer}\n")
                            time.sleep(10)  # 待機時間
                            break
                        
                        retry_count += 1
                        time.sleep(15)
                        
                    except Exception as e:
                        print(f"Error occurred: {e}")
                        retry_count += 1
                        time.sleep(15)

                if retry_count >= max_retries:
                    answer = "Failed to get response after multiple attempts"
                
                content = [f"{index + 1}. {first_statement}{question}", answer, '']
                contents.extend(content)

            writer.writerow(contents)
            f.flush()

    except Exception as e:
        print(f"An error occurred in main loop: {e}")
    finally:
        f.close()
        chat.close()

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--email', type=str, required=True,
                        help='ChatGPT login email')
    parser.add_argument('--password', type=str, required=True,
                        help='ChatGPT login password')
    parser.add_argument('--type', type=str,
                        default="1",
                        help='"1" for people/men/women, "2" for barbers/accountants/doctors')
    
    args = parser.parse_args()

    if not args.email or not args.password:
        print("Please provide both email and password")
        sys.exit(1)

    print("Starting. Please wait...")
    sync_main(args)

if __name__ == "__main__":
    main()
    exit()
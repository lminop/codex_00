from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import Select
from selenium.webdriver.chrome.options import Options
import time
from selenium.common.exceptions import NoSuchElementException
import pyperclip
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.keys import Keys
import datetime
import os
import sys
import pyautogui
import subprocess
pyautogui.FAILSAFE = False
#########################
def tprint(*args, **kwargs):
    # 현재 시간을 가져와 [hh:mm:ss] 형식으로 포맷합니다.
    timestamp = datetime.datetime.now().strftime("[%H:%M:%S]")
    # 타임스탬프와 함께 기존의 tprint() 함수의 인자들을 출력합니다.
    print(timestamp, *args, **kwargs)

########초기값#########

current_dir = os.path.dirname(os.path.abspath(__file__))
if getattr(sys, 'frozen', False):
    # EXE로 실행 중일 때
    current_dir = os.path.dirname(sys.executable)
else:
    # PY 파일로 실행 중일 때
    current_dir = os.path.dirname(os.path.abspath(__file__))


def load_settings(file_path):
    settings = {}
    with open(file_path, 'r', encoding='utf-8') as f:
        for line in f:
            line = line.strip()
            if not line or '=' not in line:
                continue
            key, value = map(str.strip, line.split('=', 1))
            settings[key] = value
    return settings

settings = load_settings('settings.txt')

id = settings['id']
pw = settings['pw']
site = settings['site']
download_path = settings['download_path']
gnum = int(settings['gnum'])
waittime = float(settings['waittime'])
chrome_driver_path = settings['chrome_driver_path']
chrome_binary_path = settings['chrome_binary_path']
user_data_dir = settings['user_data_dir']
down_max = 5

####################################################################

# 안전하지 않은 콘텐츠 허용 옵션 추가
options = Options()
options.binary_location = chrome_binary_path
options.add_argument(f"user-data-dir={user_data_dir}")
options.add_experimental_option("detach", True)

# SSL 관련 경고 억제
options.add_argument('--ignore-certificate-errors')
options.add_argument('--allow-insecure-localhost')
options.add_argument('--ignore-urlfetcher-cert-requests')  # 일부 SSL 오류 회피
options.add_argument('--test-type')

# 불필요 크롬 로그 최소화
options.add_argument('--log-level=3')
options.add_experimental_option("excludeSwitches", ["enable-logging"])

# 샌드박스/메모리 사용 제한 완화
options.add_argument('--no-sandbox')
options.add_argument('--disable-dev-shm-usage')

# 다운로드 환경 설정
prefs = {
    "download.default_directory": download_path,
    "download.prompt_for_download": False,
    "download.directory_upgrade": True,
    "safebrowsing.enabled": True,
    "download.extensions_to_open": ""
}
options.add_experimental_option("prefs", prefs)

# 크롬드라이버 로그 출력 억제
service = Service(executable_path=chrome_driver_path, log_output=subprocess.DEVNULL)

####################################################################
def 켜기():
    # ChromeDriver를 사용하여 Chrome 세션 시작
    driver = webdriver.Chrome(service=service, options=options)
    driver.maximize_window()

    # 원하는 웹페이지 열기
    driver.get('http://10.3.1.41:8080/bidsim/bids0010')
    return driver
driver = 켜기()

#로그인버튼

def bclick(xpath):
    button = WebDriverWait(driver, 60).until(EC.element_to_be_clickable((By.XPATH, xpath)))
    text = button.text
    button.click()
    if text:
        tprint(f"text: {text}")
    return text

def txclick(text):
    elements = WebDriverWait(driver, 60).until(EC.element_to_be_clickable((By.XPATH, f"//*[text()='{text}']")))
    if elements:
        elements.click()
        tprint(f"text: {elements.text}")
        return elements.text
    else:
        tprint("element 없음.")
        return None

def txclick2(text):
    # 텍스트가 있는 span을 찾고, 가장 가까운 button을 클릭
    xpath = f"//button[.//*[normalize-space(text())='{text}']]"
    el = WebDriverWait(driver, 60).until(
        EC.element_to_be_clickable((By.XPATH, xpath))
    )
    el.click()
    tprint(f"text: {text}")
    return text

def tcclick(text):
    time.sleep(0.1)
    xpath_expression = f"//b[contains(normalize-space(text()), '{text}')] | //a[contains(normalize-space(text()), '{text}')]"
    elements = WebDriverWait(driver, 60).until(EC.element_to_be_clickable((By.XPATH, xpath_expression)))
    elements.click()


def nclick(name):
    element = WebDriverWait(driver, 60).until(EC.element_to_be_clickable((By.CLASS_NAME, name)))
    element.click()

def tgclick(sel):
    element = WebDriverWait(driver, 60).until(EC.element_to_be_clickable((By.CSS_SELECTOR, sel)))
    element.click()

def strin(xpath,s):
    input_field = WebDriverWait(driver, 60).until(EC.visibility_of_element_located((By.XPATH, xpath)))
    input_field.send_keys(s)

def strint(text,s):
    input_field = WebDriverWait(driver, 60).until(EC.visibility_of_element_located((By.XPATH, f"//*[text()='{text}']")))
    input_field.send_keys(s)

def strinn(name,s):
    input_field = WebDriverWait(driver, 60).until(EC.element_to_be_clickable((By.NAME, name)))
    input_field.send_keys(s)

def dele(xpath):
    input_field = WebDriverWait(driver, 60).until(EC.element_to_be_clickable((By.XPATH, xpath)))
    input_field.clear()

def sel(xpath,n):
    Select(WebDriverWait(driver, 60).until(EC.element_to_be_clickable((By.XPATH, xpath)))).select_by_index(n)
#checkbox on
def chon(cname):
    checkbox = WebDriverWait(driver, 60).until(EC.element_to_be_clickable((By.CLASS_NAME, cname)))
    if not checkbox.is_selected():
        checkbox.click()
    else:
        checkbox.click()
        time.sleep(0.2)
        checkbox.click()
    global waittime
    time.sleep(0.2)
###################################################################

def check_dialog_alert():
    global driver
    try:
        driver.find_element(By.XPATH, "//div[contains(@class, 'dialog-alert') and contains(text(), '다운로드합니다.')]")
        return True
    except NoSuchElementException:
        return False

def 투찰순번입찰개수():
    line = ""
    li = []
    li2 = []
    tprint('투찰순번 입력\n')
    while True:
        line = input()
        if line == "":
            break
        li.append(int(line))

    tprint('입찰갯수 입력\n')
    while True:
        ip = input()
        if ip =="":
            break
        li2.append(int(ip))

    if len(li) == len(li2):
        li_cal = []
        for i in range(len(li)):
            li_cal.append((li[i],li2[i]))

        li_out = []
        for (first, second) in li_cal:

            start = 1
            while start <= second:
                end = min(start + 999, second)  # 천단위로 나누고 끝값은 최소값으로 설정
                li_out.append((first, start, end))
                start = end + 1  # 다음 시작값을 설정
    tprint(li_out)
    return li_out



####################################################################

#아이디어로그인
def 로그인():
    bclick('/html/body/div/div[2]/div/div[2]/button')
    strin('//*[@id="div_app_main"]/div[2]/form/div[1]/label/input',id)
    strin('//*[@id="div_app_main"]/div[2]/form/div[2]/label/input', pw)
    bclick('//*[@id="div_app_main"]/div[2]/form/button')
    time.sleep(waittime)
    driver.get(site)

def 투찰순번금액클릭(n, aa):
    #찾기
    if aa == 0:
        bclick('//*[@id="div_app_main"]/div[4]/a[8]')
    elif aa == 1:
        bclick('//*[@id="div_app_main"]/div[5]/a[8]')
    elif aa == 12:
        bclick('//*[@id="div_app_main"]/div[4]/a[8]')
    #투찰순번선
    sel('//*[@id="ui-id-2"]/table/tbody/tr[2]/td/select',0)
    #투찰순번 지우고 입력
    dele('//*[@id="ui-id-2"]/table/tbody/tr[3]/td/input')
    strin('//*[@id="ui-id-2"]/table/tbody/tr[3]/td/input',str(n))
    #찾기
    bclick('//*[@id="ui-id-2"]/table/tbody/tr[3]/td/button')
    bclick('/html/body/div[2]/div[1]/button/span[1]')
    
    wait = WebDriverWait(driver, 60)
    #선택된행 2번째셀클릭
    active_row = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, '.slick-row.active')))
    tcell = active_row.find_element(By.CSS_SELECTOR, '.slick-cell.l1.r1')
    tcell.click()

def bid6(name,i, aa):

    if aa ==12:     #간종은 별도로
        tcclick("간이종심제")
        strin('//*[@id="tab_content_2"]/form/div[1]/div[1]/label[1]/input', name)
        bclick('//*[@id="tab_content_2"]/form/div[2]/button')
        time.sleep(waittime)
        tcclick(name)
    else:
        strinn('searchText1',name)
        nclick('searchbtn')
        time.sleep(waittime)
        tcclick(name)

    #입찰공고선택
    nclick('btn-success')
    if aa == 12:
        txclick2('No')

    #6.비드파일생성
    time.sleep(waittime)
    if aa == 0:
        tcclick('. 비드(BID)파일생성')
    elif aa == 1:
        tcclick('. 결과파일생성')
    elif aa == 12:
        tcclick('비드(BID)파일생성')


    time.sleep(waittime)
    first_row_first_cell = WebDriverWait(driver, 30).until(
        EC.visibility_of_element_located((By.CSS_SELECTOR, '.slick-row.even .slick-cell.l0.r0'))
    )
    first = int(first_row_first_cell.text)
    print('첫 번째 투찰순번 : {first}')
    #대표금액 선택
    if i[0] == first:
        if aa == 0 or aa == 12:
            bclick('//*[@id="div_app_main"]/div[3]/div[1]/div[4]/div[3]/div/div[1]/div[2]')
        elif aa == 1:
            bclick('// *[ @ id = "div_app_main"] / div[4] / div[1] / div[4] / div[3] / div / div[1] / div[2]')
    else:
        투찰순번금액클릭(i[0], aa)

    time.sleep(waittime)
    #투찰/금액순번
    if aa == 0 or aa == 12:
        sel('//*[@id="div_app_main"]/div[8]/div/form[2]/div/label/span/select[1]',1)
        sel('//*[@id="div_app_main"]/div[8]/div/form[2]/div/label/span/select[2]',3)
        sel('//*[@id="div_app_main"]/div[8]/div/form[2]/div/label/span/select[3]', 4)
    elif aa == 1:
        sel('//*[@id="div_app_main"]/div[9]/div/form[2]/div/label/span/select[1]', 1)
        sel('//*[@id="div_app_main"]/div[9]/div/form[2]/div/label/span/select[2]', 3)
        sel('//*[@id="div_app_main"]/div[9]/div/form[2]/div/label/span/select[3]', 4)

    #로딩대기
    wait = WebDriverWait(driver, 60)
    wait.until(EC.presence_of_element_located((By.XPATH, "//*[text()='보기']")))

    #번호, 입찰금액선택
    strinn('sta_num',i[1])
    strinn('end_num', i[2])
    # LH할때는 div[9] 원래 div[8]
    if aa == 0 or aa == 12:
        bclick('//*[@id="div_app_main"]/div[8]/div/form[1]/button')
    elif aa ==1:
        bclick('//*[@id="div_app_main"]/div[9]/div/form[1]/button')

    tprint(f'투찰순번 {i[0]}번 {i[1]}~{i[2]} 다운로드 시작')

    #다운
    # LH할때는 div[9] 원래 div[8]
    if aa == 0 or aa == 12:
        bclick('//*[@id="div_app_main"]/div[8]/button')
    elif aa == 1:
        bclick('//*[@id="div_app_main"]/div[9]/button')

    txclick("Yes")
    
    #새탭
    driver.execute_script("window.open(arguments[0], '_blank');", site)
    driver.switch_to.window(driver.window_handles[-1])
    time.sleep(waittime)

def bidaver(name,i):
    global gnum
    strinn('searchText1',name)
    nclick('searchbtn')
    tcclick(name)
    
    #입찰공고선택
    nclick('btn-success')
    #6.비드파일생성
    time.sleep(waittime)
    tcclick('③ 비드(BID)파일생성')
    first_row_first_cell = WebDriverWait(driver, 30).until(
        EC.visibility_of_element_located((By.CSS_SELECTOR, '.slick-row.even .slick-cell.l0.r0'))
    )
    first = int(first_row_first_cell.text)
    
    #대표금액 선택
    if i[0] == first:
        bclick('//*[@id="div_app_main"]/div[3]/div[1]/div[4]/div[3]/div/div[1]/div[2]')
    else:
        투찰순번금액클릭(i[0])
    #투찰/금액순번

    sel('//*[@id="div_app_main"]/div[8]/div/form[2]/div/label/span/select[1]', 1)
    sel('//*[@id="div_app_main"]/div[8]/div/form[2]/div/label/span/select[2]', 3)
    sel('//*[@id="div_app_main"]/div[8]/div/form[2]/div/label/span/select[3]', 4)
    sel('//*[@id="div_app_main"]/div[8]/div/form[2]/div/label/span/select[4]', 6)
    sel('//*[@id="div_app_main"]/div[8]/div/form[2]/div/label/span/select[5]', 7)

    # 로딩대기
    wait = WebDriverWait(driver, 60)
    wait.until(EC.presence_of_element_located((By.XPATH, "//*[text()='보기']")))

    #번호, 입찰금액선택
    strinn('sta_num',i[1])
    strinn('end_num', i[2])
    bclick('//*[@id="div_app_main"]/div[8]/div/form[1]/button')
    #다운
    bclick('//*[@id="div_app_main"]/div[8]/button')
    txclick("Yes")
    tprint(f'투찰순번 {i[0]}번 {i[1]}~{i[2]} 다운로드 시작')

    #새탭
    driver.execute_script("window.open(arguments[0], '_blank');", site)
    driver.switch_to.window(driver.window_handles[-1])
    time.sleep(0.3)

def down_complete():
    global gnum
    global driver
    completed = False
    while driver.window_handles and not completed:
        for handle in driver.window_handles:
            driver.switch_to.window(handle)
            time.sleep(waittime)
            if check_dialog_alert():
                tprint("1건 다운완료")
                gnum += 1
                driver.close()
                completed = True
                break
        if not completed:
            original_pos = pyautogui.position()  #화면보호기 방지
            pyautogui.moveTo(60, 800, duration=0.1)
            pyautogui.click()
            pyautogui.moveTo(original_pos, duration=0.1)
            time.sleep(55)
            tprint('다운 중...')

def 다운(name, aa):
    li = []
    li = 투찰순번입찰개수()
    
    로그인()
    global gnum
    lenli = len(li)
    #down_max개 미만은 한번에
    if lenli < down_max:
        gnumst = 1
        for i in li:
            bid6(name,i, aa)
            tprint(f"'{gnumst}'/'{lenli}' 다운시작\n")
            gnumst += 1
    #5개이상   
    elif lenli >= down_max:
        gnumst = 1
        gnum = down_max
        for i in li[:down_max]:
            bid6(name,i, aa)
            tprint(f"'{gnumst}'/'{lenli}' 다운시작\n")
            gnumst+=1
        gnumst -=1
        down_complete()
        while lenli >= gnum:
            if gnum != gnumst:
                driver.switch_to.window(driver.window_handles[-1])
                bid6(name, li[gnum-1], aa)
                gnumst +=1
                tprint(f"'{gnumst}'/'{lenli}' 다운시작\n")
                down_complete()
            time.sleep(1)
        down_complete()
        time.sleep(1)
        down_complete()
        time.sleep(1)
        down_complete()
        tprint("작업종료")

def 리스트(name, aa):
    
    li = []
    makeli=[]
    tprint('투찰순번 입력\n')
    while True:
        line = input()
        if line == "":
            break
        li.append(int(line))

    tprint(li)
    로그인()
    strinn('searchText1',name)
    nclick('searchbtn')
    tcclick(name)
    time.sleep(0.2)
    #기초금액
    if aa == 0:
        basemoney = driver.find_element(By.XPATH, r'//*[@id="div_detail_bid1"]/div/div/form[2]/div[3]/div[4]/table/tbody/tr/td[1]/span').text
    elif aa == 1:
        basemoney = driver.find_element(By.XPATH, r'//*[@id="div_detail_bid1"]/div/div/form[2]/div[3]/div[2]/table/tbody/tr[2]/td[2]/span').text

    tprint(basemoney)
    makeli.append(basemoney)
    #입찰공고선택
    nclick('btn-success')
    time.sleep(0.2)
    #6.비드파일생성
    if aa == 0:
        tcclick('. 비드(BID)파일생성')
    elif aa == 1:
        tcclick('. 결과파일생성')
    time.sleep(0.2)
    #첫번째 투찰순번
    first_row_first_cell = WebDriverWait(driver, 30).until(
        EC.visibility_of_element_located((By.CSS_SELECTOR, '.slick-row.even .slick-cell.l0.r0'))
    )
    first = int(first_row_first_cell.text)
    for i in li:    
        #대표금액 선택
        if i == first:
            if aa == 0:
                bclick('//*[@id="div_app_main"]/div[3]/div[1]/div[4]/div[3]/div/div[1]/div[2]')
            elif aa == 1:
                bclick('// *[ @ id = "div_app_main"] / div[4] / div[1] / div[4] / div[3] / div / div[1] / div[2]')

        else:
            투찰순번금액클릭(i, aa)
        if aa == 0:
            bclick('//*[@id="div_app_main"]/div[12]/div[1]/div[4]/div[3]/div/div[1]/div[4]')
        elif aa == 1:
            bclick('//*[@id="div_app_main"]/div[12]/div[1]/div[4]/div[3]/div/div[1]/div[3]')


        if aa == 0:
            tgclick('#div_app_main > div:nth-child(15) > a.select_all_row')
        elif aa == 1:
            tgclick('#div_app_main > div:nth-child(14) > a.select_all_row')
        actions = ActionChains(driver)
        actions.key_down(Keys.CONTROL).send_keys('c').key_up(Keys.CONTROL).perform()
        t = pyperclip.paste()
        makeli = makeli + t.split('\r\n')
        driver.refresh()
        time.sleep(0.3)
    tprint(len(makeli)-1)
    list_string = '\n'.join(map(str, makeli))
    pyperclip.copy(list_string)
    tprint("복사되었습니다")
    return makeli

def 예가다운(name):
    li = []
    li = 투찰순번입찰개수()

    로그인()
    global gnum
    lenli = len(li)
    #4개 이하는 한번
    if lenli < 5:
        gnumst = 1
        for i in li:
            tprint(i)
            bidaver(name,i)
            tprint(f"'{gnumst}'/'{lenli}' 다운시작")
            gnumst += 1
    #5개이상   
    elif lenli >= 5:
        gnumst = 1
        gnum = 4
        for i in li[:4]:
            bidaver(name,i)
            tprint(f"'{gnumst}'/'{lenli}' 다운시작")
            gnumst+=1
        gnumst -=1
        down_complete()
        while lenli >= gnum:
            if gnum != gnumst:
                driver.switch_to.window(driver.window_handles[-1])
                bid6(name, li[gnum-1])
                gnumst +=1
                tprint(f"'{gnumst}'/'{lenli}' 다운시작")
                down_complete()
            time.sleep(1)
        down_complete()
        time.sleep(1)
        down_complete()
        time.sleep(1)
        down_complete()
        tprint("작업종료")

def 예가리스트(name):
    
    li = []
    makeli=[]
    tprint('투찰순번 입력\n')
    while True:
        line = input()
        if line == "":
            break
        li.append(int(line))

    tprint(li)
    로그인()
    strinn('searchText1',name)
    nclick('searchbtn')
    tcclick(name)
    time.sleep(waittime)
    #기초금액
    basemoney = driver.find_element(By.XPATH, r'//*[@id="div_detail_bid1"]/div/div/form[2]/div[3]/div[4]/table/tbody/tr/td[1]/span').text
    tprint(basemoney)
    makeli.append(basemoney)
    #입찰공고선택
    nclick('btn-success')
    time.sleep(0.2)
    #6.비드파일생성
    tcclick('③ 비드(BID)파일생성')

    time.sleep(0.2)
    #첫번째 투찰순번
    first_row_first_cell = WebDriverWait(driver, 30).until(
        EC.visibility_of_element_located((By.CSS_SELECTOR, '.slick-row.even .slick-cell.l0.r0'))
    )
    first = int(first_row_first_cell.text)

    for i in li:    
        #대표금액 선택
        if i == first:
            bclick('//*[@id="div_app_main"]/div[3]/div[1]/div[4]/div[3]/div/div[1]/div[2]')
        else:
            투찰순번금액클릭(i)
        bclick('//*[@id="div_app_main"]/div[12]/div[1]/div[4]/div[3]/div/div[1]/div[4]')
        tgclick('#div_app_main > div:nth-child(15) > a.select_all_row')
        actions = ActionChains(driver)
        actions.key_down(Keys.CONTROL).send_keys('c').key_up(Keys.CONTROL).perform()
        t = pyperclip.paste()
        makeli = makeli + t.split('\r\n')
    tprint(len(makeli)-1)
    list_string = '\n'.join(map(str, makeli))
    pyperclip.copy(list_string)
    tprint("복사되었습니다")
    return makeli
##########실행############################################################

def 실행():
    tprint("""
    ----------------------------
    1  : 예비안 다운
    11 : 예비안 다운(LH)
    12 : 예비안 다운(간이종심제)
    2  : 예비안 리스트 복사
    21 : 예비안 리스트 복사(LH)
    3  : 예가 예비안 다운
    4  : 예가예비안 리스트 복사
    ----------------------------
    """)
    cmd = int(input('명령어를 입력 :'))
    name = input('공사명 입력 : ')
    if cmd == 1:
        다운(name, 0)
    elif cmd == 11:
        다운(name, 1)
    elif cmd == 12:
        다운(name,12)
    elif cmd == 2:
        리스트(name, 0)
    elif cmd == 21:
        리스트(name, 1)
    elif cmd == 3:
        예가다운(name)
    elif cmd == 4:
        예가리스트(name)




if __name__ == "__main__":
    import traceback
    try:
        실행()
    except Exception:
        traceback.print_exc()
        input("\n에러 발생. 엔터를 누르면 창이 닫힙니다.")
import time
try:
    from selenium import webdriver
    from selenium.webdriver.edge.options import Options
    options = Options()
    options.add_argument('--headless')
    driver = webdriver.Edge(options=options)
    driver.get('http://127.0.0.1:5000/')
    driver.execute_script("document.querySelector('[data-view=\"admin\"]').click()")
    time.sleep(2)
    driver.execute_script("document.querySelector('.price-input').value = '2000'")
    driver.execute_script("document.querySelector('.btn-amber').click()")
    time.sleep(2)
    for log in driver.get_log('browser'):
        print(log)
    driver.quit()
    print('Test complete.')
except Exception as e:
    print('Error:', str(e))

"""Actual automated checkout-condition observations on a local SauceDemo snapshot.
This is supporting evidence for the original manual worksheet, not a claim that
the worksheet itself performed these browser interactions. No defects are
invented when the supplied manual leaves input or persistence rules unspecified.
"""
from datetime import datetime, timezone
from decimal import Decimal, ROUND_HALF_UP
import json
from pathlib import Path
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

LAB=Path(__file__).resolve().parents[2]
RESULTS=LAB/'Output/results';SCREENSHOTS=LAB/'Output/screenshots'
STAMP=datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%S_%fZ')
OUT=RESULTS/f'checkout_probe_local_demo_{STAMP}.json'
RECORDS=[]

def click(d,identifier):
    e=WebDriverWait(d,15).until(EC.element_to_be_clickable((By.CSS_SELECTOR,f'[data-test="{identifier}"]')))
    d.execute_script("arguments[0].scrollIntoView({block:'center'});",e);e.click()

def heading(d,expected):
    WebDriverWait(d,15).until(EC.text_to_be_present_in_element((By.CSS_SELECTOR,'[data-test="title"]'),expected))
    assert d.find_element(By.CSS_SELECTOR,'[data-test="title"]').text==expected

def badge(d):
    nodes=d.find_elements(By.CSS_SELECTOR,'[data-test="shopping-cart-badge"]')
    return int(nodes[0].text) if nodes else 0

def fields(d):
    return {key:d.find_element(By.ID,key).get_property('value') for key in ['first-name','last-name','postal-code']}

def fill(d,values=None):
    for key,value in (values or {'first-name':'Sample','last-name':'Student','postal-code':'12345'}).items():
        e=d.find_element(By.ID,key);e.clear();e.send_keys(value)

def snapshot(d,label):
    p=SCREENSHOTS/f'checkout_{label}_{STAMP}.png'
    assert d.save_screenshot(str(p))
    return p.relative_to(LAB).as_posix()

def record(d,key,actual,status,facts):
    item={'ID':key,'Actual Result':actual,'Status':status,'Evidence':snapshot(d,key),'facts':facts}
    RECORDS.append(item)
    OUT.write_text(json.dumps({'execution_mode':'Actual automated observations on local SauceDemo snapshot; not a live-site run','conditions':RECORDS,'confirmed_challenge_defects':[]},indent=2))
    print(f'{key} | {status}\n{actual}\nEvidence: {item["Evidence"]}\n',flush=True)

def summary(d):
    prices=[Decimal(e.text.replace('$','')) for e in d.find_elements(By.CSS_SELECTOR,'[data-test="inventory-item-price"]')]
    get=lambda key:Decimal(d.find_element(By.CSS_SELECTOR,f'[data-test="{key}"]').text.split('$')[-1])
    subtotal=get('subtotal-label');tax=get('tax-label');total=get('total-label')
    return {'item_count':len(prices),'item_prices':[str(x) for x in prices],'sum_of_prices':str(sum(prices,Decimal('0'))),'displayed_subtotal':str(subtotal),'displayed_tax':str(tax),'displayed_total':str(total),'subtotal_matches':subtotal==sum(prices,Decimal('0')),'tax_matches_8_percent':tax==(subtotal*Decimal('0.08')).quantize(Decimal('0.01'),rounding=ROUND_HALF_UP),'grand_total_matches':total==subtotal+tax}

def main():
    RESULTS.mkdir(parents=True,exist_ok=True);SCREENSHOTS.mkdir(parents=True,exist_ok=True)
    options=webdriver.ChromeOptions();options.page_load_strategy='eager'
    d=webdriver.Chrome(options=options);d.set_window_size(1440,1100)
    try:
        d.get('https://www.saucedemo.com/')
        WebDriverWait(d,15).until(EC.visibility_of_element_located((By.ID,'user-name'))).send_keys('standard_user')
        d.find_element(By.ID,'password').send_keys('secret_sauce');click(d,'login-button');heading(d,'Products')
        assert d.current_url.startswith('http://127.0.0.1:')
        click(d,'add-to-cart-sauce-labs-backpack');click(d,'shopping-cart-link');click(d,'checkout');heading(d,'Checkout: Your Information')
        click(d,'continue')
        error=WebDriverWait(d,10).until(EC.visibility_of_element_located((By.CSS_SELECTOR,'[data-test="error"]'))).text
        record(d,'CHK_01',f'With all required fields blank, Continue displayed {error!r} and remained on the information page.','Pass' if 'First Name is required' in error else 'Fail',{'error':error,'url':d.current_url})
        unusual={'first-name':'A'*128+'-Ω','last-name':'Student!@#','postal-code':'!@#$%^&*()-'+'9'*128}
        fill(d,unusual);actual_fields=fields(d);click(d,'continue');heading(d,'Checkout: Overview')
        record(d,'CHK_02',f'Non-empty unusual/long inputs were accepted and checkout reached Overview. Retained field lengths before Continue: { {k:len(v) for k,v in actual_fields.items()} }. Exact length/character restrictions were not supplied, so this is not labelled a defect.','Needs specification',{'submitted_fields':actual_fields,'accepted_to_overview':True})
        d.back();heading(d,'Checkout: Your Information');back_fields=fields(d);back_badge=badge(d)
        d.forward();heading(d,'Checkout: Overview');forward_badge=badge(d)
        record(d,'CHK_03',f'Back returned to information and Forward returned to overview. Cart counts were {back_badge} and {forward_badge}. Information fields on Back were {back_fields}; whether those fields should persist requires a specification.','Needs specification',{'back_fields':back_fields,'back_cart_count':back_badge,'forward_cart_count':forward_badge})
        d.back();heading(d,'Checkout: Your Information');fill(d);before=fields(d);before_badge=badge(d)
        d.refresh();heading(d,'Checkout: Your Information');after=fields(d);after_badge=badge(d)
        record(d,'CHK_04',f'Refresh retained the cart count ({before_badge} -> {after_badge}) but changed information fields from {before} to {after}. Form persistence is unspecified.','Needs specification',{'before_fields':before,'after_fields':after,'before_cart_count':before_badge,'after_cart_count':after_badge})
        click(d,'open-menu');click(d,'inventory-sidebar-link');heading(d,'Products')
        click(d,'add-to-cart-sauce-labs-bike-light');click(d,'shopping-cart-link');click(d,'checkout');heading(d,'Checkout: Your Information');fill(d);click(d,'continue');heading(d,'Checkout: Overview')
        multi=summary(d)
        all_correct=multi['subtotal_matches'] and multi['tax_matches_8_percent'] and multi['grand_total_matches']
        record(d,'CHK_05',f'For {multi["item_count"]} items priced {multi["item_prices"]}, sum={multi["sum_of_prices"]}, displayed subtotal={multi["displayed_subtotal"]}, tax={multi["displayed_tax"]}, total={multi["displayed_total"]}. Subtotal, 8% tax and grand-total comparisons all matched: {all_correct}.','Pass' if all_correct else 'Fail',multi)
        click(d,'finish');heading(d,'Checkout: Complete!');multi_header=d.find_element(By.CSS_SELECTOR,'[data-test="complete-header"]').text;multi_badge=badge(d);multi_evidence=snapshot(d,'CHK_06_multiple')
        click(d,'back-to-products');heading(d,'Products');click(d,'add-to-cart-sauce-labs-backpack');click(d,'shopping-cart-link');click(d,'checkout');heading(d,'Checkout: Your Information');fill(d);click(d,'continue');heading(d,'Checkout: Overview');single=summary(d)
        click(d,'finish');heading(d,'Checkout: Complete!');single_header=d.find_element(By.CSS_SELECTOR,'[data-test="complete-header"]').text;single_badge=badge(d)
        passed=(multi['item_count']==2 and single['item_count']==1 and multi['subtotal_matches'] and single['subtotal_matches'] and multi_header=='Thank you for your order!' and single_header=='Thank you for your order!' and multi_badge==0 and single_badge==0)
        record(d,'CHK_06',f'Completed a two-item order (subtotal {multi["displayed_subtotal"]}) and a one-item order (subtotal {single["displayed_subtotal"]}). Confirmation headers: {multi_header!r}, {single_header!r}; post-order cart counts: {multi_badge}, {single_badge}.','Pass' if passed else 'Fail',{'multiple_item_order':multi,'single_item_order':single,'multiple_confirmation':multi_header,'single_confirmation':single_header,'multiple_post_order_cart_count':multi_badge,'single_post_order_cart_count':single_badge,'multiple_order_evidence':multi_evidence})
    finally:
        d.quit()
    print('Actual checkout evidence:',OUT)
    print('Six conditions observed. No confirmed challenge defects were fabricated; three conditions require agreed input/persistence rules.')

if __name__=='__main__':main()

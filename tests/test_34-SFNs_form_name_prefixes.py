# Generated from Selenium IDE
# Test name: t34 - SFNs: form name prefixes
import pytest
import time
import json
from selenium import webdriver
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

class Test_34_SFNs_form_name_prefixes:
  def setup_method(self, method):
    self.driver = self.selectedBrowser
    self.vars = {}
  def teardown_method(self, method):
    self.driver.quit()

  def test_34_SFNs_form_name_prefixes(self):
    self.driver.get("http://127.0.0.1/")
    self.driver.find_element(By.LINK_TEXT, "My Projects").click()
    assert len(self.driver.find_elements(By.XPATH, "//*[@id=\"table-proj_table\"][contains(.,'REDCap UI Tweaker Test')]")) > 0
    self.driver.find_element(By.CSS_SELECTOR, "a[href$=\"ControlCenter/index.php\"]").click()
    self.driver.find_element(By.CSS_SELECTOR, "a[href$=\"ExternalModules/manager/control_center.php\"]").click()
    WebDriverWait(self.driver, 30).until(expected_conditions.presence_of_element_located((By.CSS_SELECTOR, "tr[data-module=\"redcap_ui_tweaker\"] button.external-modules-configure-button")))
    self.driver.find_element(By.CSS_SELECTOR, "tr[data-module=\"redcap_ui_tweaker\"] button.external-modules-configure-button").click()
    WebDriverWait(self.driver, 30).until(expected_conditions.presence_of_element_located((By.NAME, "static-form-names")))
    self.driver.execute_script("sessionStorage.setItem('test-savedsetting',JSON.stringify([$('[name=\"static-form-names\"]').prop('checked'),$('[name=\"fields-form-name-prefix\"]').prop('checked')]))")
    None if (element := self.driver.find_element(By.NAME, "static-form-names")).is_selected() else element.click()
    None if (element := self.driver.find_element(By.NAME, "fields-form-name-prefix")).is_selected() else element.click()
    self.driver.find_element(By.CSS_SELECTOR, "#external-modules-configure-modal .modal-footer .save").click()
    time.sleep(2)
    self.driver.find_element(By.LINK_TEXT, "My Projects").click()
    self.driver.find_element(By.LINK_TEXT, "REDCap UI Tweaker Test").click()
    self.driver.find_element(By.CSS_SELECTOR, "a[href*=\"Design/online_designer.php\"]").click()
    self.driver.execute_script("showAddForm();addNewFormReveal('demographics')")
    assert len(self.driver.find_elements(By.ID, "new_form_var-demographics")) > 0
    self.driver.find_element(By.ID, "new_form-demographics").send_keys("Form2")
    self.driver.find_element(By.ID, "new_form_var-demographics").send_keys("form2")
    self.driver.execute_script("addNewForm('demographics')")
    time.sleep(1)
    self.driver.execute_script("$('#south').remove()")
    self.driver.execute_script("window.location.reload()")
    WebDriverWait(self.driver, 30).until(expected_conditions.presence_of_element_located((By.ID, "south")))
    self.driver.find_element(By.LINK_TEXT, "Form2").click()
    self.driver.execute_script("openAddQuesForm('','',0,0)")
    WebDriverWait(self.driver, 30).until(expected_conditions.presence_of_element_located((By.XPATH, "//div[@aria-describedby='div_add_field']")))
    self.driver.execute_script("setTimeout(function(){if($('#field_name').val().indexOf('form2_')==0)$('#field_name').attr('data-testprefix','1')},3000)")
    WebDriverWait(self.driver, 30).until(expected_conditions.presence_of_element_located((By.CSS_SELECTOR, "#field_name[data-testprefix]")))
    assert len(self.driver.find_elements(By.CSS_SELECTOR, "#field_name[data-testprefix]")) > 0
    self.driver.find_element(By.XPATH, "//div[@aria-describedby='div_add_field']//button[contains(.,'Close')]").click()
    self.driver.find_element(By.CSS_SELECTOR, "a[href*=\"ProjectSetup/index.php\"]").click()
    self.driver.find_element(By.CSS_SELECTOR, "a[href*=\"Design/online_designer.php\"]").click()
    self.driver.find_element(By.CSS_SELECTOR, ".formActionDropdownTrigger[onclick*=\"form2\"]").click()
    self.driver.find_element(By.CSS_SELECTOR, "a[onclick*=\"deleteForm(\"]").click()
    self.driver.find_element(By.XPATH, "//button[contains(.,'Yes, delete it')]").click()
    time.sleep(2)
    self.driver.find_element(By.CSS_SELECTOR, "a[href$=\"ControlCenter/index.php\"]").click()
    self.driver.find_element(By.CSS_SELECTOR, "a[href$=\"ExternalModules/manager/control_center.php\"]").click()
    WebDriverWait(self.driver, 30).until(expected_conditions.presence_of_element_located((By.CSS_SELECTOR, "tr[data-module=\"redcap_ui_tweaker\"] button.external-modules-configure-button")))
    self.driver.find_element(By.CSS_SELECTOR, "tr[data-module=\"redcap_ui_tweaker\"] button.external-modules-configure-button").click()
    WebDriverWait(self.driver, 30).until(expected_conditions.presence_of_element_located((By.NAME, "static-form-names")))
    self.driver.execute_script("$('[name=\"static-form-names\"]').prop('checked',JSON.parse(sessionStorage.getItem('test-savedsetting'))[0]);$('[name=\"fields-form-name-prefix\"]').prop('checked',JSON.parse(sessionStorage.getItem('test-savedsetting'))[1])")
    time.sleep(0.2)
    self.driver.find_element(By.CSS_SELECTOR, "#external-modules-configure-modal .modal-footer .save").click()
    time.sleep(2)

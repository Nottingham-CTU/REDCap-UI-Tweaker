# Generated from Selenium IDE
# Test name: t13 - Submit options
import pytest
import time
import json
from selenium import webdriver
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

class Test_13_Submit_options:
  def setup_method(self, method):
    self.driver = self.selectedBrowser
    self.vars = {}
  def teardown_method(self, method):
    self.driver.quit()

  def test_13_Submit_options(self):
    self.driver.get("http://127.0.0.1/")
    self.driver.find_element(By.LINK_TEXT, "My Projects").click()
    assert len(self.driver.find_elements(By.XPATH, "//*[@id=\"table-proj_table\"][contains(.,'REDCap UI Tweaker Test')]")) > 0
    self.driver.find_element(By.CSS_SELECTOR, "a[href$=\"ControlCenter/index.php\"]").click()
    self.driver.find_element(By.CSS_SELECTOR, "a[href$=\"ExternalModules/manager/control_center.php\"]").click()
    WebDriverWait(self.driver, 30).until(expected_conditions.presence_of_element_located((By.CSS_SELECTOR, "tr[data-module=\"redcap_ui_tweaker\"] button.external-modules-configure-button")))
    self.driver.find_element(By.CSS_SELECTOR, "tr[data-module=\"redcap_ui_tweaker\"] button.external-modules-configure-button").click()
    WebDriverWait(self.driver, 30).until(expected_conditions.presence_of_element_located((By.CSS_SELECTOR, "[name=\"submit-option-tweak\"]")))
    self.driver.execute_script("sessionStorage.setItem('test-savedsetting',JSON.stringify([$('[name=\"submit-option-tweak\"]:checked').val(),$('[name=\"submit-option-define\"]').val(),$('[name=\"submit-option-custom\"]').prop('checked')]))")
    self.driver.execute_script("//SETDESC:Click \"Defined submit options\"")
    self.driver.find_element(By.CSS_SELECTOR, "[name=\"submit-option-tweak\"][value=\"2\"]").click()
    self.driver.find_element(By.CSS_SELECTOR, "[name=\"submit-option-define\"]").send_keys("continue,record")
    None if not (element := self.driver.find_element(By.CSS_SELECTOR, "[name=\"submit-option-custom\"]")).is_selected() else element.click()
    self.driver.execute_script("$('[name=\"submit-option-custom\"]').prop('checked',false)")
    self.driver.find_element(By.CSS_SELECTOR, "#external-modules-configure-modal .modal-footer .save").click()
    time.sleep(2)
    self.driver.find_element(By.LINK_TEXT, "My Projects").click()
    self.driver.find_element(By.LINK_TEXT, "REDCap UI Tweaker Test").click()
    self.driver.find_element(By.CSS_SELECTOR, "a[href*=\"online_designer.php\"]").click()
    self.driver.find_element(By.LINK_TEXT, "Basic Demography Form").click()
    self.driver.find_element(By.CSS_SELECTOR, "#comments-tr [data-field-action=\"edit-field\"]").click()
    time.sleep(1)
    self.driver.execute_script("$('#field_annotation').val('@SAVEOPTIONS=\\'continue,exitrecord\\'')")
    self.driver.execute_script("//SETDESC:Type \"@SAVEOPTIONS='continue,exitrecord'\"")
    self.driver.find_element(By.ID, "field_annotation").send_keys("SAVESCREENSHOT")
    self.driver.find_element(By.CSS_SELECTOR, ".ui-dialog-buttonset .ui-button[style*=\"bold\"]").click()
    self.driver.find_element(By.CSS_SELECTOR, "a[href*=\"record_status_dashboard.php\"]").click()
    self.driver.find_element(By.CSS_SELECTOR, "button.btn-rcgreen[onclick*=\"DataEntry/record_home.php\"]").click()
    self.driver.execute_script("$(function(){setTimeout(function(){if ([...new Set($('[id^=\"submit-btn-\"]:not([id=\"submit-btn-dropdown\"])').map(function(){return this.id}).get())].join(';') == 'submit-btn-savecontinue;submit-btn-saverecord') document.body.setAttribute('data-submitoptions',1)},2000)})")
    WebDriverWait(self.driver, 30).until(expected_conditions.presence_of_element_located((By.CSS_SELECTOR, "body[data-submitoptions]")))
    self.driver.execute_script("//SETDESC:Assert submit options specified in system settings displayed")
    self.driver.find_element(By.ID, "__SUBMITBUTTONS__-div").send_keys("SAVESCREENSHOT")
    assert len(self.driver.find_elements(By.CSS_SELECTOR, "body[data-submitoptions]")) > 0
    self.driver.find_element(By.CSS_SELECTOR, "a[href$=\"ControlCenter/index.php\"]").click()
    self.driver.find_element(By.CSS_SELECTOR, "a[href$=\"ExternalModules/manager/control_center.php\"]").click()
    WebDriverWait(self.driver, 30).until(expected_conditions.presence_of_element_located((By.CSS_SELECTOR, "tr[data-module=\"redcap_ui_tweaker\"] button.external-modules-configure-button")))
    self.driver.find_element(By.CSS_SELECTOR, "tr[data-module=\"redcap_ui_tweaker\"] button.external-modules-configure-button").click()
    WebDriverWait(self.driver, 30).until(expected_conditions.presence_of_element_located((By.CSS_SELECTOR, "[name=\"submit-option-tweak\"]")))
    None if (element := self.driver.find_element(By.CSS_SELECTOR, "[name=\"submit-option-custom\"]")).is_selected() else element.click()
    self.driver.find_element(By.CSS_SELECTOR, "#external-modules-configure-modal .modal-footer .save").click()
    time.sleep(2)
    self.driver.find_element(By.LINK_TEXT, "My Projects").click()
    self.driver.find_element(By.LINK_TEXT, "REDCap UI Tweaker Test").click()
    self.driver.find_element(By.CSS_SELECTOR, "a[href*=\"ExternalModules/manager/project.php\"]").click()
    WebDriverWait(self.driver, 30).until(expected_conditions.presence_of_element_located((By.CSS_SELECTOR, "tr[data-module=\"redcap_ui_tweaker\"] button.external-modules-configure-button")))
    self.driver.find_element(By.CSS_SELECTOR, "[data-module=\"redcap_ui_tweaker\"] .external-modules-configure-button").click()
    self.driver.find_element(By.CSS_SELECTOR, "[name=\"submit-option\"]").click()
    self.driver.find_element(By.CSS_SELECTOR, "[name=\"submit-option\"]").send_keys("record,exitrecord")
    self.driver.find_element(By.CSS_SELECTOR, "#external-modules-configure-modal .modal-footer .save").click()
    time.sleep(2)
    self.driver.find_element(By.CSS_SELECTOR, "a[href*=\"record_status_dashboard.php\"]").click()
    self.driver.find_element(By.CSS_SELECTOR, "button.btn-rcgreen[onclick*=\"DataEntry/record_home.php\"]").click()
    self.driver.execute_script("$(function(){if ([...new Set($('[id^=\"submit-btn-\"]:not([id=\"submit-btn-dropdown\"])').map(function(){return this.id}).get())].join(';') == 'submit-btn-savecontinue;submit-btn-saveexitrecord') document.body.setAttribute('data-submitoptions',1)})")
    WebDriverWait(self.driver, 30).until(expected_conditions.presence_of_element_located((By.CSS_SELECTOR, "body[data-submitoptions]")))
    self.driver.execute_script("//SETDESC:Assert submit options specified in action tag displayed")
    self.driver.find_element(By.ID, "__SUBMITBUTTONS__-div").send_keys("SAVESCREENSHOT")
    assert len(self.driver.find_elements(By.CSS_SELECTOR, "body[data-submitoptions]")) > 0
    self.driver.find_element(By.CSS_SELECTOR, "a[href*=\"online_designer.php\"]").click()
    self.driver.find_element(By.LINK_TEXT, "Basic Demography Form").click()
    self.driver.find_element(By.CSS_SELECTOR, "#comments-tr [data-field-action=\"edit-field\"]").click()
    time.sleep(1)
    self.driver.execute_script("$('#field_annotation').val('')")
    self.driver.execute_script("//SETDESC:Clear field annotation")
    self.driver.find_element(By.ID, "field_annotation").send_keys("SAVESCREENSHOT")
    self.driver.find_element(By.CSS_SELECTOR, ".ui-dialog-buttonset .ui-button[style*=\"bold\"]").click()
    self.driver.find_element(By.CSS_SELECTOR, "a[href*=\"record_status_dashboard.php\"]").click()
    self.driver.find_element(By.CSS_SELECTOR, "button.btn-rcgreen[onclick*=\"DataEntry/record_home.php\"]").click()
    self.driver.execute_script("$(function(){if ([...new Set($('[id^=\"submit-btn-\"]:not([id=\"submit-btn-dropdown\"])').map(function(){return this.id}).get())].join(';') == 'submit-btn-saverecord;submit-btn-saveexitrecord') document.body.setAttribute('data-submitoptions',1)})")
    WebDriverWait(self.driver, 30).until(expected_conditions.presence_of_element_located((By.CSS_SELECTOR, "body[data-submitoptions]")))
    self.driver.execute_script("//SETDESC:Assert submit options specified in project settings displayed")
    self.driver.find_element(By.ID, "__SUBMITBUTTONS__-div").send_keys("SAVESCREENSHOT")
    assert len(self.driver.find_elements(By.CSS_SELECTOR, "body[data-submitoptions]")) > 0
    self.driver.find_element(By.CSS_SELECTOR, "a[href*=\"ExternalModules/manager/project.php\"]").click()
    WebDriverWait(self.driver, 30).until(expected_conditions.presence_of_element_located((By.CSS_SELECTOR, "tr[data-module=\"redcap_ui_tweaker\"] button.external-modules-configure-button")))
    self.driver.find_element(By.CSS_SELECTOR, "tr[data-module=\"redcap_ui_tweaker\"] .external-modules-configure-button").click()
    self.driver.execute_script("$('[name=\"submit-option\"]').val('')")
    self.driver.find_element(By.CSS_SELECTOR, "#external-modules-configure-modal .modal-footer .save").click()
    time.sleep(2)
    self.driver.find_element(By.CSS_SELECTOR, "a[href$=\"ControlCenter/index.php\"]").click()
    self.driver.find_element(By.CSS_SELECTOR, "a[href$=\"ExternalModules/manager/control_center.php\"]").click()
    WebDriverWait(self.driver, 30).until(expected_conditions.presence_of_element_located((By.CSS_SELECTOR, "tr[data-module=\"redcap_ui_tweaker\"] button.external-modules-configure-button")))
    self.driver.find_element(By.CSS_SELECTOR, "tr[data-module=\"redcap_ui_tweaker\"] button.external-modules-configure-button").click()
    WebDriverWait(self.driver, 30).until(expected_conditions.presence_of_element_located((By.CSS_SELECTOR, "[name=\"submit-option-tweak\"]")))
    self.driver.execute_script("$('[name=\"submit-option-define\"]').val(JSON.parse(sessionStorage.getItem('test-savedsetting'))[1]);$('[name=\"submit-option-tweak\"][value=\"'+JSON.parse(sessionStorage.getItem('test-savedsetting'))[0]+'\"]').click();$('[name=\"submit-option-custom\"]').prop('checked',JSON.parse(sessionStorage.getItem('test-savedsetting'))[2])")
    self.driver.execute_script("//SETDESC:Reset submit options")
    self.driver.find_element(By.CSS_SELECTOR, "[name=\"submit-option-tweak\"][value=\"2\"]").send_keys("SAVESCREENSHOT")
    self.driver.find_element(By.CSS_SELECTOR, "#external-modules-configure-modal .modal-footer .save").click()
    time.sleep(2)

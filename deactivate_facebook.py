#!/usr/bin/env python3
"""
Facebook Account Deactivation Script
-----------------------------------
This script automates the process of deactivating a Facebook account using Selenium.
"""

import os
import time
import argparse
import getpass
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException


class FacebookDeactivator:
    """Class to handle Facebook account deactivation process."""
    
    def __init__(self, headless=False):
        """Initialize the Facebook deactivator with browser options.
        
        Args:
            headless (bool): Run browser in headless mode if True
        """
        self.url = "https://www.facebook.com"
        self.options = webdriver.ChromeOptions()
        
        if headless:
            self.options.add_argument("--headless")
        
        self.options.add_argument("--disable-notifications")
        self.options.add_argument("--disable-infobars")
        self.options.add_argument("--mute-audio")
        self.options.add_argument("--no-sandbox")
        self.options.add_argument("--disable-extensions")
        self.options.add_argument("--disable-gpu")
        self.options.add_argument("--disable-dev-shm-usage")
        
        self.driver = None
    
    def start_browser(self):
        """Start the Chrome browser with configured options."""
        try:
            self.driver = webdriver.Chrome(options=self.options)
            self.driver.maximize_window()
            print("[+] Browser started successfully")
            return True
        except Exception as e:
            print(f"[!] Error starting browser: {e}")
            return False
    
    def login(self, email, password):
        """Login to Facebook account.
        
        Args:
            email (str): Facebook account email
            password (str): Facebook account password
            
        Returns:
            bool: True if login successful, False otherwise
        """
        try:
            print("[*] Navigating to Facebook login page...")
            self.driver.get(self.url)
            
            # Wait for email field and enter email
            email_field = WebDriverWait(self.driver, 10).until(
                EC.presence_of_element_located((By.ID, "email"))
            )
            email_field.clear()
            email_field.send_keys(email)
            
            # Enter password
            password_field = self.driver.find_element(By.ID, "pass")
            password_field.clear()
            password_field.send_keys(password)
            
            # Click login button
            login_button = self.driver.find_element(By.NAME, "login")
            login_button.click()
            
            # Wait for login to complete
            time.sleep(5)
            
            # Check if login was successful by looking for the Facebook logo
            try:
                WebDriverWait(self.driver, 10).until(
                    EC.presence_of_element_located((By.XPATH, "//a[@aria-label='Facebook']"))
                )
                print("[+] Login successful")
                return True
            except TimeoutException:
                # Check if there's an error message
                try:
                    error_message = self.driver.find_element(By.CLASS_NAME, "uiHeaderTitle")
                    print(f"[!] Login failed: {error_message.text}")
                except NoSuchElementException:
                    print("[!] Login failed: Unknown error")
                return False
                
        except Exception as e:
            print(f"[!] Error during login: {e}")
            return False
    
    def navigate_to_deactivation_page(self):
        """Navigate to the account deactivation settings page."""
        try:
            # Go to settings page
            print("[*] Navigating to Facebook settings...")
            self.driver.get("https://www.facebook.com/settings")
            time.sleep(3)
            
            # Navigate to Your Facebook Information
            print("[*] Navigating to account management...")
            self.driver.get("https://www.facebook.com/settings?tab=your_facebook_information")
            time.sleep(3)
            
            # Click on Deactivation and Deletion
            print("[*] Navigating to deactivation page...")
            self.driver.get("https://www.facebook.com/deactivate/")
            time.sleep(3)
            
            return True
        except Exception as e:
            print(f"[!] Error navigating to deactivation page: {e}")
            return False
    
    def deactivate_account(self, reason="I don't find Facebook useful", password=None):
        """Perform the account deactivation process.
        
        Args:
            reason (str): Reason for deactivation
            password (str): Account password for confirmation
            
        Returns:
            bool: True if deactivation successful, False otherwise
        """
        try:
            # Select deactivation option
            print("[*] Selecting deactivation option...")
            deactivate_radio = WebDriverWait(self.driver, 10).until(
                EC.presence_of_element_located((By.XPATH, "//input[@value='DEACTIVATE']"))
            )
            deactivate_radio.click()
            time.sleep(2)
            
            # Click continue button
            continue_button = self.driver.find_element(By.XPATH, "//button[contains(text(), 'Continue')]")
            continue_button.click()
            time.sleep(3)
            
            # Select reason for leaving
            print("[*] Selecting reason for deactivation...")
            reason_options = {
                "I don't find Facebook useful": "//span[contains(text(), \"I don't find Facebook useful\")]",
                "I have a privacy concern": "//span[contains(text(), 'I have a privacy concern')]",
                "I have another Facebook account": "//span[contains(text(), 'I have another Facebook account')]",
                "I spend too much time using Facebook": "//span[contains(text(), 'I spend too much time using Facebook')]",
                "I don't feel safe on Facebook": "//span[contains(text(), \"I don't feel safe on Facebook\")]",
                "Other": "//span[contains(text(), 'Other')]"
            }
            
            if reason in reason_options:
                reason_xpath = reason_options[reason]
            else:
                reason_xpath = reason_options["Other"]
                
            reason_radio = WebDriverWait(self.driver, 10).until(
                EC.presence_of_element_located((By.XPATH, reason_xpath))
            )
            reason_radio.click()
            time.sleep(2)
            
            # Opt out of emails
            try:
                email_checkbox = self.driver.find_element(By.XPATH, "//input[@type='checkbox' and @name='opt_out_emails']")
                if not email_checkbox.is_selected():
                    email_checkbox.click()
                    time.sleep(1)
            except NoSuchElementException:
                print("[!] Email opt-out checkbox not found, continuing...")
            
            # Click deactivate button
            print("[*] Submitting deactivation request...")
            deactivate_button = self.driver.find_element(By.XPATH, "//button[contains(text(), 'Deactivate Account')]")
            deactivate_button.click()
            time.sleep(3)
            
            # Enter password if required
            try:
                if password:
                    password_field = WebDriverWait(self.driver, 5).until(
                        EC.presence_of_element_located((By.XPATH, "//input[@type='password']"))
                    )
                    password_field.clear()
                    password_field.send_keys(password)
                    
                    # Click continue
                    continue_button = self.driver.find_element(By.XPATH, "//button[contains(text(), 'Continue')]")
                    continue_button.click()
                    time.sleep(3)
            except TimeoutException:
                print("[*] Password confirmation not required")
            
            # Final confirmation
            try:
                final_button = WebDriverWait(self.driver, 5).until(
                    EC.presence_of_element_located((By.XPATH, "//button[contains(text(), 'Deactivate')]"))
                )
                final_button.click()
                time.sleep(5)
                
                print("[+] Account deactivation successful!")
                return True
            except TimeoutException:
                print("[!] Final deactivation button not found")
                return False
                
        except Exception as e:
            print(f"[!] Error during deactivation process: {e}")
            return False
    
    def close_browser(self):
        """Close the browser and clean up."""
        if self.driver:
            self.driver.quit()
            print("[+] Browser closed")


def main():
    """Main function to run the Facebook account deactivation script."""
    parser = argparse.ArgumentParser(description="Facebook Account Deactivation Tool")
    parser.add_argument("-e", "--email", help="Facebook account email")
    parser.add_argument("--headless", action="store_true", help="Run browser in headless mode")
    parser.add_argument("-r", "--reason", choices=[
        "I don't find Facebook useful",
        "I have a privacy concern",
        "I have another Facebook account",
        "I spend too much time using Facebook",
        "I don't feel safe on Facebook",
        "Other"
    ], default="I don't find Facebook useful", help="Reason for deactivation")
    
    args = parser.parse_args()
    
    # Get email if not provided
    email = args.email
    if not email:
        email = input("Enter your Facebook email: ")
    
    # Get password securely
    password = getpass.getpass("Enter your Facebook password: ")
    
    # Create deactivator instance
    deactivator = FacebookDeactivator(headless=args.headless)
    
    try:
        # Start browser
        if not deactivator.start_browser():
            print("[!] Failed to start browser. Exiting...")
            return
        
        # Login to Facebook
        if not deactivator.login(email, password):
            print("[!] Login failed. Exiting...")
            deactivator.close_browser()
            return
        
        # Navigate to deactivation page
        if not deactivator.navigate_to_deactivation_page():
            print("[!] Failed to navigate to deactivation page. Exiting...")
            deactivator.close_browser()
            return
        
        # Confirm with user
        print("\n" + "="*50)
        print("WARNING: You are about to deactivate your Facebook account.")
        print("This will temporarily disable your account until you log in again.")
        print("="*50)
        confirm = input("\nDo you want to continue with deactivation? (yes/no): ")
        
        if confirm.lower() in ["yes", "y"]:
            # Deactivate account
            deactivator.deactivate_account(reason=args.reason, password=password)
        else:
            print("[*] Deactivation cancelled by user")
    
    except KeyboardInterrupt:
        print("\n[!] Process interrupted by user")
    
    finally:
        # Clean up
        deactivator.close_browser()


if __name__ == "__main__":
    main()
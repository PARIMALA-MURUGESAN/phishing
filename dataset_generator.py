import pandas as pd
import os

def generate_dataset():
    data = {
        'text': [
            # Phishing Emails
            "Your bank account has been compromised. Click here to verify your identity: http://secure-login-bank.com",
            "URGENT: Your password expires in 24 hours. Update it now at http://bit.ly/update-pass",
            "Congratulations! You've won a $1000 Amazon gift card. Claim now: http://free-gifts.net/claim",
            "Action required: Your Netflix subscription payment failed. Please update payment info: http://netflix-billing.com",
            "Security alert: Unusual login detected from Russia. Verify your account: http://verify-account-security.ru",
            "Limited offer! Get 90% off on all items. Shop now: http://cheap-deals.xyz",
            "Dear customer, your invoice #55432 is overdue. View details: http://invoice-viewer.zip",
            "Internal Memo: CEO has requested you to buy Apple gift cards for the team. Send codes to ceo@company-office.com",
            "You have a new voicemail. Listen here: http://voicemail-portal.online/play",
            "Tax Refund: You are eligible for a refund of $450. Fill out the form: http://irs-refund-gov.com",
            # Safe Emails
            "Hey, are we still meeting for lunch at 12:30?",
            "The weekly project status meeting is scheduled for tomorrow at 10 AM in the conference room.",
            "Please find the attached report for Q1 performance. Let me know if you have questions.",
            "Don't forget to submit your timecard by Friday afternoon.",
            "The new office furniture has arrived and will be installed over the weekend.",
            "Happy Birthday! Hope you have a great day and a wonderful year ahead.",
            "Can you review the documentation for the latest release? I've added a few sections.",
            "The team dinner is confirmed for Tuesday. See the link for the restaurant menu: https://www.restaurant.com/menu",
            "Reminder: The mandatory security training must be completed by the end of the month.",
            "I'll be out of the office next Monday. For any urgent matters, please contact Sarah."
        ],
        'label': [1]*10 + [0]*10  # 1 for Phishing, 0 for Safe
    }

    df = pd.DataFrame(data)
    
    # Save to CSV
    os.makedirs('phishing', exist_ok=True)
    csv_path = os.path.join('phishing', 'email_dataset.csv')
    df.to_csv(csv_path, index=False)
    print(f"Dataset generated and saved to {csv_path}")

if __name__ == "__main__":
    generate_dataset()

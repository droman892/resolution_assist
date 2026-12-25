"""Hand-written problems behind the made-up test tickets.

Each problem has two separate sets of wordings. Past tickets use the `solved`
ones. The reworded and buried new tickets use the `fresh` ones, so a search
cannot score on those by finding a sentence it has already seen. The easier
styles, same words and misspelled, reuse `solved` wordings on purpose. Problems come in groups that
share a subject but need different fixes ("printer offline" and "printer
jams"), so matching on the subject alone gives a wrong answer.
"""

from typing import NamedTuple


class Problem(NamedTuple):
    key: str
    group: str
    subject: str
    solved: tuple[str, str, str]
    fresh: tuple[str, str, str]
    fix: str


PROBLEMS: tuple[Problem, ...] = (
    # Printers
    Problem(
        "printer_offline",
        "printer",
        "printer",
        (
            "The printer shows as offline on every computer.",
            "Printer says offline even though it is switched on.",
            "Our office printer went offline and jobs sit in the queue.",
        ),
        (
            "Nothing comes out when I hit print, the job just waits forever.",
            "The laser machine by the front desk is out of order, none of us can reach it.",
            "Can't get any documents onto paper, my laptop acts like the device isn't there.",
        ),
        "The printer had picked up a new network address. Reserved a fixed address and re-added it.",
    ),
    Problem(
        "printer_jam",
        "printer",
        "printer",
        (
            "The printer keeps jamming on every second page.",
            "Paper jam error on the printer, but there is no paper stuck.",
            "Printer jams whenever we use tray two.",
        ),
        (
            "Sheets get crumpled and stuck halfway through.",
            "It chews up the pages and then stops working.",
            "I have to open the back and pull out torn paper every few minutes.",
        ),
        "The pickup rollers were worn. Replaced the roller kit.",
    ),
    Problem(
        "printer_faded",
        "printer",
        "printer",
        (
            "Printer output is very faded on the left side.",
            "The printer prints with white streaks down the page.",
            "Pages from the printer are too light to read.",
        ),
        (
            "Everything comes out pale, you can hardly see the text.",
            "Half of each sheet looks washed out.",
            "Our invoices have blank vertical lines through them.",
        ),
        "The toner cartridge was nearly empty and unevenly spread. Replaced the cartridge.",
    ),
    # Signing in
    Problem(
        "password_expired",
        "login",
        "password",
        (
            "My password expired and I cannot log in.",
            "Login says the password has expired.",
            "Password expired over the weekend, now the login is refused.",
        ),
        (
            "I was off for three months and now it won't take my credentials because they are too old.",
            "It tells me I have to pick a new passphrase but never shows me where.",
            "Can't sign on, something about my secret word being past its date.",
        ),
        "Forced a password reset and sent the user a new reset link.",
    ),
    Problem(
        "account_locked",
        "login",
        "account",
        (
            "My account is locked after too many login attempts.",
            "Account locked, login will not accept my password.",
            "The login page says this account has been locked.",
        ),
        (
            "I typed it wrong a few times and now I am shut out completely.",
            "It says to contact an administrator after five bad tries.",
            "My user got blocked because my phone kept sending the old credentials.",
        ),
        "Unlocked the account and removed an old saved password from the user's phone.",
    ),
    Problem(
        "mfa_new_phone",
        "login",
        "login code",
        (
            "I got a new phone and the login code app is empty.",
            "Login asks for a code but my old phone is gone.",
            "Cannot log in, the authenticator app on my new phone has no codes.",
        ),
        (
            "I replaced my mobile and can't get past the second step.",
            "It wants six digits that only my lost handset could show.",
            "Upgraded my cell yesterday and the verification numbers didn't move over.",
        ),
        "Checked the user's identity, cleared the old device and enrolled the new phone.",
    ),
    Problem(
        "reset_mail_missing",
        "login",
        "reset email",
        (
            "The password reset email never arrives.",
            "I asked for a password reset three times and got no email.",
            "Password reset link is not reaching my inbox.",
        ),
        (
            "I click forgot password and then nothing shows up in my mail.",
            "Still waiting for the message that lets me choose a new one.",
            "The recovery link you say was sent isn't in my junk folder either.",
        ),
        "The user's mail filter was blocking our sender address. Added it to the allowed list.",
    ),
    # Email
    Problem(
        "mail_not_sending",
        "email",
        "email",
        (
            "Emails are stuck in the outbox and will not send.",
            "I can receive email but I cannot send any.",
            "Email will not send, it stays in the outbox.",
        ),
        (
            "Messages I write never leave, though new ones still come in.",
            "My replies aren't going anywhere, clients say they got nothing.",
            "Outgoing mail is dead, incoming is fine.",
        ),
        "The outgoing mail server setting used an old port. Corrected the port and encryption setting.",
    ),
    Problem(
        "mailbox_full",
        "email",
        "mailbox",
        (
            "Mailbox is full and new email is rejected.",
            "People get a bounce saying my mailbox is full.",
            "I have a mailbox quota warning and no email is arriving.",
        ),
        (
            "Customers tell me their messages come back because I have no space left.",
            "Nothing new has landed since this morning, it says I'm over my storage limit.",
            "I need to delete stuff before anyone can write to me again.",
        ),
        "Archived mail older than two years and raised the mailbox size limit.",
    ),
    Problem(
        "mail_to_spam",
        "email",
        "email",
        (
            "Our emails to customers go to their spam folder.",
            "Customers find our email in spam.",
            "Email from our domain is marked as spam by other companies.",
        ),
        (
            "Clients keep discovering our quotes in their junk.",
            "Recipients never notice what we write because it is filtered as unwanted.",
            "Everything we send out is being treated like a scam.",
        ),
        "The domain was missing its sender verification records. Added the SPF and DKIM records.",
    ),
    # Network
    Problem(
        "wifi_drops",
        "network",
        "wifi",
        (
            "The wifi drops every few minutes in the meeting room.",
            "Wifi keeps disconnecting on my laptop.",
            "Wifi connection drops during calls.",
        ),
        (
            "I lose the internet over and over, then it comes back by itself.",
            "The wireless cuts out whenever I walk to the back office.",
            "My video chats freeze because the signal goes away again and again.",
        ),
        "Two access points used the same channel. Moved one to a free channel.",
    ),
    Problem(
        "wifi_password_rejected",
        "network",
        "wifi",
        (
            "Wifi says incorrect password on my new laptop.",
            "The wifi will not accept the password we were given.",
            "Cannot join the wifi, password is rejected.",
        ),
        (
            "The key on the poster doesn't let me onto the wireless.",
            "Visitors can't get online, it says the passphrase is wrong.",
            "I type exactly what is on the card and the network turns me away.",
        ),
        "The wifi password had been changed last week. Shared the new one and updated the poster.",
    ),
    Problem(
        "vpn_timeout",
        "network",
        "VPN",
        (
            "The VPN times out when I connect from home.",
            "VPN connection fails with a timeout.",
            "VPN will not connect, it times out after a minute.",
        ),
        (
            "I can't reach company systems remotely, the secure tunnel just spins and gives up.",
            "Working from my kitchen today and the remote access client never gets through.",
            "It sits on connecting for ages and then quits, only when I'm out of the office.",
        ),
        "The home router blocked the VPN protocol. Switched the client to the fallback port.",
    ),
    Problem(
        "vpn_no_shares",
        "network",
        "VPN",
        (
            "VPN connects but I cannot open the shared drive.",
            "Connected to VPN, but the shared folders do not load.",
            "The VPN is up and the shared drive is still missing.",
        ),
        (
            "The secure tunnel is on, yet the team files aren't there.",
            "From home I get online fine but the S: letter has disappeared.",
            "Remote access says it's connected and I still can't see our department documents.",
        ),
        "The VPN profile was missing the internal name server. Pushed an updated profile.",
    ),
    # Computers
    Problem(
        "laptop_no_power",
        "computer",
        "laptop",
        (
            "My laptop will not turn on at all.",
            "Laptop does not turn on, no lights.",
            "The laptop is dead and will not turn on when plugged in.",
        ),
        (
            "I press the button and absolutely nothing happens, the screen stays black.",
            "My notebook won't start up this morning, not even a beep.",
            "The computer is completely lifeless even with the charger in.",
        ),
        "Held the power button for thirty seconds to clear the charge, then replaced the faulty charger.",
    ),
    Problem(
        "laptop_battery",
        "computer",
        "laptop",
        (
            "Laptop battery only lasts twenty minutes.",
            "The laptop battery drains very fast.",
            "Laptop battery goes from full to empty in under an hour.",
        ),
        (
            "It dies almost as soon as I pull the plug.",
            "I can't get through one meeting without the charger.",
            "The charge disappears while I'm just reading a document.",
        ),
        "The battery had worn to under half its capacity. Replaced the battery.",
    ),
    Problem(
        "computer_slow",
        "computer",
        "computer",
        (
            "My computer is very slow after the update.",
            "Computer runs slow and programs take minutes to open.",
            "The computer has been really slow since Monday.",
        ),
        (
            "Everything lags, I click and wait forever.",
            "The PC crawls, even typing shows up late.",
            "It takes a coffee break just to launch the browser.",
        ),
        "The disk was almost full after an update. Removed old update files and extra startup programs.",
    ),
    Problem(
        "blue_screen",
        "computer",
        "computer",
        (
            "Computer crashes with a blue screen twice a day.",
            "Blue screen error and then the computer restarts.",
            "The computer shows a blue screen when I open the video app.",
        ),
        (
            "It suddenly reboots by itself and I lose my work.",
            "A sad face with some stop code appears and then it starts over.",
            "The PC keeps dying in the middle of calls and coming back up.",
        ),
        "A faulty graphics driver caused the crashes. Rolled the driver back to the previous version.",
    ),
    # Screens and sound
    Problem(
        "monitor_not_detected",
        "display",
        "monitor",
        (
            "The second monitor is not detected.",
            "My external monitor shows no signal.",
            "Monitor not detected when I plug in the dock.",
        ),
        (
            "Only one of my two screens lights up.",
            "The big display on my desk stays dark when I connect my laptop.",
            "I can't extend my desktop, it acts as if nothing is attached.",
        ),
        "The dock firmware was out of date. Updated the firmware and replaced the video cable.",
    ),
    Problem(
        "monitor_flicker",
        "display",
        "monitor",
        (
            "My monitor flickers all day.",
            "The monitor flickers when I scroll.",
            "Monitor flickering makes it hard to work.",
        ),
        (
            "The picture blinks constantly and gives me a headache.",
            "My screen flashes on and off for a split second at a time.",
            "The image keeps shimmering, especially on dark pages.",
        ),
        "The refresh rate was set higher than the cable supports. Lowered it to 60 Hz.",
    ),
    Problem(
        "mic_muted",
        "sound",
        "microphone",
        (
            "My microphone does not work in video calls.",
            "Nobody can hear me, the microphone is not working.",
            "The microphone is not picked up by the meeting app.",
        ),
        (
            "I can listen to everyone but they get silence from me.",
            "People keep telling me I'm on mute when I'm not.",
            "My voice doesn't come through on the headset.",
        ),
        "The meeting app did not have permission to use the microphone. Allowed it in the privacy settings.",
    ),
    Problem(
        "no_sound",
        "sound",
        "speakers",
        (
            "There is no sound from my speakers.",
            "Speakers stopped working, no sound in any program.",
            "No sound on my computer since the update.",
        ),
        (
            "I can't hear anything, videos play silently.",
            "Audio is gone, even the system beeps.",
            "The others can hear me but I can't hear them.",
        ),
        "Sound was going to a disconnected headset. Set the speakers as the default output.",
    ),
    # Files
    Problem(
        "file_deleted",
        "files",
        "file",
        (
            "I deleted a file from the shared drive by accident.",
            "A folder on the shared drive was deleted, please restore it.",
            "Need to restore a deleted file from last week.",
        ),
        (
            "The spreadsheet I need has vanished and I think I removed it.",
            "Somebody wiped our project directory, can we get it back?",
            "I threw away the wrong document and emptied the bin.",
        ),
        "Restored the item from the previous night's backup.",
    ),
    Problem(
        "file_access_denied",
        "files",
        "shared folder",
        (
            "I get access denied when I open the shared folder.",
            "Access denied on the finance folder.",
            "The shared drive says I do not have permission to this folder.",
        ),
        (
            "I moved to a new team and can't get into their documents.",
            "My coworker opens it without trouble but I'm not allowed in.",
            "It says I'm not authorized to view the budget directory.",
        ),
        "The user was missing from the team's access group. Added them after their manager approved.",
    ),
    Problem(
        "file_locked",
        "files",
        "file",
        (
            "The file is locked for editing by another user.",
            "Spreadsheet opens read only because it is locked by another user.",
            "File locked by someone who left the company.",
        ),
        (
            "I can look at the workbook but can't change anything, it claims Dana has it open.",
            "It only lets me save a copy because somebody else supposedly is in there.",
            "Nobody is using the document, yet it won't let me type in it.",
        ),
        "Closed the stale session on the file server that was still holding the file.",
    ),
    Problem(
        "sync_stuck",
        "files",
        "file sync",
        (
            "Cloud files are not syncing to my laptop.",
            "File sync is stuck on processing changes.",
            "Sync has been paused with an error for two days.",
        ),
        (
            "What I save at the office never appears on my other machine.",
            "My coworker sees an old version of what I edited yesterday.",
            "The little arrows keep spinning and my folders are out of date.",
        ),
        "One file had a name with an unsupported character. Renamed it and restarted the sync client.",
    ),
    # Billing
    Problem(
        "charged_twice",
        "billing",
        "invoice",
        (
            "We were charged twice for this month.",
            "There are two charges for the same invoice.",
            "Duplicate charge on our credit card for the subscription.",
        ),
        (
            "The same amount left our bank account two times.",
            "Why did you take the money again when we already paid?",
            "I see a double payment on the statement.",
        ),
        "A retry after a timeout had created a second charge. Refunded it.",
    ),
    Problem(
        "card_declined",
        "billing",
        "card",
        (
            "Our credit card is declined when we pay the invoice.",
            "Payment failed, the card was declined.",
            "The card is declined but it works everywhere else.",
        ),
        (
            "I can't pay you, it keeps refusing our Visa.",
            "Your checkout won't accept our payment though the bank says all is well.",
            "Tried settling the bill three times and each attempt bounced.",
        ),
        "The billing postcode did not match the card. Corrected the address and the payment went through.",
    ),
    Problem(
        "invoice_wrong_address",
        "billing",
        "invoice",
        (
            "The invoice shows our old address.",
            "Please correct the company address on our invoice.",
            "Invoice has the wrong address and accounting rejects it.",
        ),
        (
            "We moved offices and your bills still list the previous location.",
            "Our bookkeeper needs the paperwork reissued with the right street.",
            "The document you sent carries details from before our relocation.",
        ),
        "Updated the billing profile and issued the invoice again.",
    ),
    Problem(
        "cancel_subscription",
        "billing",
        "subscription",
        (
            "I cannot find how to cancel our subscription.",
            "Please cancel our subscription at the end of the month.",
            "The cancel subscription button does nothing.",
        ),
        (
            "We don't want to renew, how do we stop?",
            "I'd like to end our plan before the next payment.",
            "We are leaving for another product, please close things out.",
        ),
        "Only the account owner can cancel. Confirmed with the owner and ended the plan at the period end.",
    ),
    # Web application
    Problem(
        "export_empty",
        "app",
        "export",
        (
            "The CSV export is empty.",
            "Report export downloads a file with no rows.",
            "Export to CSV gives only the header line.",
        ),
        (
            "When I download the numbers I get a blank spreadsheet.",
            "The report looks right on screen but the saved copy has no data.",
            "I pulled last month's figures and there was nothing under the column titles.",
        ),
        "A saved date filter hid every row. Cleared the filter and the export was complete.",
    ),
    Problem(
        "import_rejected",
        "app",
        "import",
        (
            "The CSV import rejects every row.",
            "Import fails with an invalid date error.",
            "CSV import says the date column is invalid.",
        ),
        (
            "I'm trying to load our customer list and it refuses all of it.",
            "Uploading the spreadsheet ends with hundreds of complaints about days and months.",
            "None of my records get in when I bring them over from Excel.",
        ),
        "The dates were day first and the import expects year first. Converted the column.",
    ),
    Problem(
        "page_blank",
        "app",
        "dashboard",
        (
            "The dashboard page is blank after login.",
            "Dashboard shows a blank white page.",
            "Blank dashboard in the browser since the new release.",
        ),
        (
            "I get in and then there is just an empty screen.",
            "The main view doesn't load, all white, no menu.",
            "After your upgrade last night the home screen has nothing on it.",
        ),
        "The browser kept an old copy of the page. Cleared the site data and reloaded.",
    ),
    Problem(
        "error_500",
        "app",
        "ticket form",
        ("Error 500 when I save the form.", "Saving gives error 500.", "I get error 500 each time I submit the form."),
        (
            "Pressing submit throws a server failure and my text is lost.",
            "It blows up with something went wrong whenever I try to store my changes.",
            "Can't get my entry recorded, an internal problem message pops up.",
        ),
        "A special character in the notes field broke saving. Removed it and released a correction.",
    ),
    Problem(
        "notifications_missing",
        "app",
        "notifications",
        (
            "I do not get notifications for new tickets.",
            "Notifications stopped working for ticket updates.",
            "No notifications when a ticket is assigned to me.",
        ),
        (
            "Nobody tells me when work lands on my plate.",
            "I only find out about replies if I go and look.",
            "The alerts I used to get have dried up.",
        ),
        "Notifications were switched off in the user's profile. Turned them back on.",
    ),
    # Phones and office equipment
    Problem(
        "desk_phone_dead",
        "phone",
        "desk phone",
        (
            "My desk phone says not registered.",
            "Desk phone is offline and cannot make calls.",
            "The desk phone has no dial tone.",
        ),
        (
            "I pick up the receiver and it's silent.",
            "The handset at reception is down, nobody can ring us.",
            "Can't dial out from my landline, the little display shows an error.",
        ),
        "The network port had been turned off. Enabled the port and restarted the phone.",
    ),
    Problem(
        "voicemail_pin",
        "phone",
        "voicemail",
        ("I forgot my voicemail PIN.", "Voicemail does not accept my PIN.", "Please reset the PIN for my voicemail."),
        (
            "I can't listen to my recorded messages, it keeps asking for a number I don't remember.",
            "The code for my answering service stopped working.",
            "Callers left me recordings but I'm unable to get to them without the digits.",
        ),
        "Reset the voicemail PIN and had the user choose a new one.",
    ),
    Problem(
        "badge_denied",
        "access",
        "badge",
        (
            "My badge does not open the office door.",
            "Badge reader shows red and the door stays locked.",
            "New badge is not working on the main door.",
        ),
        (
            "I had to be let in by a coworker, my card does nothing at the entrance.",
            "The scanner blinks and I'm stuck outside.",
            "My access pass stopped working at the gate this morning.",
        ),
        "The badge was never activated for that door group. Activated it.",
    ),
    Problem(
        "card_reader_offline",
        "access",
        "card reader",
        (
            "The card reader at the till is offline.",
            "Card reader will not connect, customers cannot pay by card.",
            "Payment card reader shows offline.",
        ),
        (
            "We can only take cash today, the payment terminal is out of order.",
            "Shoppers tap and nothing happens at the register.",
            "The checkout machine for plastic has stopped working.",
        ),
        "The reader had lost its pairing with the till. Paired it again and updated its software.",
    ),
    Problem(
        "projector_no_image",
        "display",
        "projector",
        (
            "The projector in the meeting room shows no image.",
            "Projector turns on but there is no picture.",
            "No image on the projector when I connect my laptop.",
        ),
        (
            "We can't show our slides on the wall, it's only a blue rectangle.",
            "The beamer lights up but my presentation never appears.",
            "The conference room screen thing is on and stays empty.",
        ),
        "The projector was set to the wrong input. Switched it to HDMI 1 and labelled the remote.",
    ),
)

# New tickets that no past ticket solves. Many share a subject with a problem
# above, which is what makes "nothing similar" hard to get right.
NO_MATCH: tuple[str, ...] = (
    "Please order a new printer for the third floor.",
    "Can the printer be set to print on both sides by default?",
    "I want to change the name shown on my account after getting married.",
    "Can two people share one login for the front desk?",
    "How do I add a signature to my email?",
    "Please set up an automatic reply on my email while I am on holiday.",
    "Can we get wifi in the car park?",
    "Do we have a guide for using the VPN on a tablet?",
    "I would like a laptop with a bigger screen.",
    "My laptop keyboard types the wrong letters.",
    "The computer fan is extremely loud.",
    "Can my monitor be mounted on an arm?",
    "We need a microphone for a town hall with two hundred people.",
    "How long do you keep backups of the shared drive?",
    "Can you send our invoices as one yearly document?",
    "Do you offer a discount for charities on the subscription?",
    "Please add a pie chart to the dashboard.",
    "Can the CSV export include the customer's phone number?",
    "Could notifications be sent to a chat channel instead?",
    "I need my desk phone moved to another room.",
    "Please print a badge for a visitor arriving on Friday.",
    "The coffee machine is leaking water.",
    "The air conditioning in the server room is too warm.",
    "Is there training for new staff next month?",
    "Our website domain name is about to run out, who renews it?",
)

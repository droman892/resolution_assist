"""Hand-written problems behind the made-up test tickets.

Each problem has two separate sets of wordings. Past tickets use the `solved`
ones. The reworded and buried new tickets use the `fresh` ones, so a search
cannot score on those by finding a sentence it has already seen. The easier
styles, same words and misspelled, reuse `solved` wordings on purpose. Problems come in groups that
share a subject but need different fixes ("printer offline" and "printer
jams"), so matching on the subject alone gives a wrong answer.

`PRACTICE` problems are for choosing settings, `TEST` problems only for the
final score. Once a method has been adjusted after seeing its test scores, move
the test problems to practice and write new ones. A new seed is not enough,
because it only shuffles the same sentences.

In `fresh` wordings, `{thing}` becomes one of the problem's `names`, so the
script can produce more versions than were typed in.
"""

from typing import NamedTuple


class Problem(NamedTuple):
    key: str
    group: str
    subject: str
    solved: tuple[str, str, str]
    fresh: tuple[str, ...]
    fix: str
    names: tuple[str, ...] = ()


PRACTICE: tuple[Problem, ...] = (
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

# Not used to choose any setting. Each has names for the script to swap in.
TEST: tuple[Problem, ...] = (
    Problem(
        "scan_not_emailed",
        "scanner",
        "scanner",
        (
            "The scanner does not send scans to my email.",
            "Scan to email fails on the office scanner.",
            "Scans never arrive in my email.",
        ),
        (
            "I copy a contract on {thing} and it never lands in my mail.",
            "{thing} says sent, but I get no file.",
            "We can't get paper into our mailboxes with {thing} any more.",
            "Documents I digitise just vanish instead of being delivered.",
        ),
        "The scanner's mail account had an expired password. Entered the new one.",
        ("the big copier", "the multifunction machine", "the copy machine"),
    ),
    Problem(
        "scan_black_line",
        "scanner",
        "scanner",
        (
            "Scans have a black line down the page.",
            "The scanner adds a dark stripe to every scan.",
            "There is a vertical line on everything I scan.",
        ),
        (
            "Every copy from {thing} has a dark streak from top to bottom.",
            "{thing} draws a mark across all my digital pages.",
            "My saved pages look like someone ran a marker along the edge.",
            "The paper is clean but the picture of it has a stripe.",
        ),
        "There was dirt on the narrow scanning glass. Cleaned the glass.",
        ("the big copier", "the document feeder", "the copy machine"),
    ),
    Problem(
        "mouse_lag",
        "input",
        "mouse",
        (
            "My wireless mouse lags and skips.",
            "The mouse pointer jumps around the screen.",
            "Mouse movement is delayed.",
        ),
        (
            "The arrow stutters when I move {thing}.",
            "{thing} reacts half a second late.",
            "I can't point at anything, the cursor hops all over.",
            "Dragging things is hopeless because {thing} keeps freezing for a moment.",
        ),
        "The receiver was behind the computer with a weak signal. Moved it to a front port and changed the battery.",
        ("my cordless mouse", "the little bluetooth mouse", "my pointer"),
    ),
    Problem(
        "mouse_double_click",
        "input",
        "mouse",
        (
            "My mouse double clicks when I click once.",
            "A single click on the mouse opens things twice.",
            "Mouse button clicks two times by itself.",
        ),
        (
            "I press once and two windows pop up.",
            "{thing} fires the button again on its own.",
            "Files open twice every time I use {thing}.",
            "Selecting text is impossible, one press counts as two.",
        ),
        "The switch under the left button was worn out. Replaced the mouse.",
        ("my mouse", "the left button", "this clicker"),
    ),
    Problem(
        "calendar_wrong_time",
        "calendar",
        "calendar",
        (
            "Meetings in my calendar are one hour off.",
            "The calendar shows the wrong time for every meeting.",
            "Calendar invites arrive with the wrong hour.",
        ),
        (
            "I keep turning up an hour early because {thing} is wrong.",
            "{thing} says ten, everyone else has eleven.",
            "All my appointments have shifted since I came back from my trip.",
            "The times people send me don't match what I see.",
        ),
        "The user's time zone was set to another country. Corrected the time zone.",
        ("my schedule", "my agenda", "the planner"),
    ),
    Problem(
        "calendar_not_visible",
        "calendar",
        "calendar",
        (
            "I cannot see my colleague's calendar.",
            "My manager's calendar shows no details.",
            "A shared calendar is missing from my list.",
        ),
        (
            "I need to know when my boss is free but {thing} is blank.",
            "My teammate shared {thing} with me and it never showed up.",
            "It only tells me she is busy, not what she is doing.",
            "I can't look at anybody's appointments except my own.",
        ),
        "The calendar was shared with free and busy times only. Raised the sharing level.",
        ("her schedule", "his agenda", "their planner"),
    ),
    Problem(
        "room_double_booked",
        "calendar",
        "meeting room",
        (
            "The meeting room was booked twice for the same time.",
            "Two teams have the same meeting room booking.",
            "Meeting room accepts two bookings at once.",
        ),
        (
            "We showed up and another group was already sitting in {thing}.",
            "{thing} was promised to us and to sales for the same slot.",
            "I reserved the space, and so did somebody else, and it let us both.",
            "How can two people hold {thing} at two o'clock?",
        ),
        "The room accepted overlapping bookings automatically. Turned that option off.",
        ("the conference room", "the boardroom", "the big room upstairs"),
    ),
    Problem(
        "webcam_black",
        "camera",
        "webcam",
        (
            "My webcam shows a black picture.",
            "The webcam turns on but the image is black.",
            "Webcam is black in every video call.",
        ),
        (
            "People hear me but see only darkness.",
            "{thing} lights up and my face doesn't appear.",
            "I'm a dark square in all my meetings.",
            "{thing} gives me nothing but a black box.",
        ),
        "The privacy cover was closed. Opened the cover on the camera.",
        ("my camera", "the built-in camera", "the laptop camera"),
    ),
    Problem(
        "webcam_in_use",
        "camera",
        "webcam",
        (
            "The webcam is in use by another application.",
            "Webcam cannot start because another program is using it.",
            "Error that my webcam is already in use.",
        ),
        (
            "It claims something else has grabbed {thing}.",
            "I can't turn on video, it says {thing} is busy.",
            "{thing} is taken by some other program and I don't know which.",
            "Video won't start, a message tells me to close other apps.",
        ),
        "A second meeting app was still running in the background. Closed it and removed it from startup.",
        ("my camera", "the built-in camera", "the camera"),
    ),
    Problem(
        "usb_blocked",
        "device",
        "USB stick",
        (
            "My USB stick is not recognized.",
            "The USB drive does not show up on my computer.",
            "USB stick is blocked on my work laptop.",
        ),
        (
            "I plug in {thing} and nothing appears.",
            "The files a client gave me on {thing} can't be opened, it says not allowed.",
            "My machine ignores {thing} completely.",
            "It tells me removable storage is forbidden.",
        ),
        "Removable drives are blocked by policy. Approved this one drive for the user.",
        ("a thumb drive", "my flash drive", "a memory stick"),
    ),
    Problem(
        "attachment_too_large",
        "email",
        "attachment",
        (
            "My email attachment is too large to send.",
            "Email rejected because the attachment exceeds the size limit.",
            "Cannot attach a big file to an email.",
        ),
        (
            "I'm trying to mail {thing} and it refuses because of the size.",
            "{thing} is forty megabytes and it won't go through.",
            "It says what I added is over the maximum.",
            "How do I get {thing} to a client when it's too heavy for a message?",
        ),
        "Mail has a 25 MB limit. Showed the user how to send a sharing link instead.",
        ("a video", "my slide deck", "the floor plan"),
    ),
    Problem(
        "pdf_wont_open",
        "files",
        "PDF",
        (
            "PDF files will not open on my computer.",
            "I get an error when I open any PDF.",
            "PDF opens as a blank window.",
        ),
        (
            "Double-clicking {thing} does nothing useful.",
            "I can't read {thing}, it asks me which program to use.",
            "{thing} my supplier sent only gives me an error box.",
            "Every form I download comes up with an unsupported format message.",
        ),
        "The reader program was missing after an update. Installed it again and made it the default.",
        ("the manual", "the contract", "the brochure"),
    ),
    Problem(
        "formula_not_updating",
        "spreadsheet",
        "spreadsheet",
        (
            "Formulas in my spreadsheet do not update.",
            "The spreadsheet total stays the same when I change a number.",
            "Spreadsheet formulas only recalculate after saving.",
        ),
        (
            "I edit a figure and the sum doesn't budge.",
            "{thing} keeps showing old results.",
            "The numbers at the bottom of {thing} are stuck.",
            "I have to close and reopen {thing} to see the right total.",
        ),
        "Calculation was set to manual. Set it back to automatic.",
        ("my workbook", "the budget sheet", "the Excel file"),
    ),
    Problem(
        "spreadsheet_freezes",
        "spreadsheet",
        "spreadsheet",
        (
            "My spreadsheet freezes when I open it.",
            "The spreadsheet program stops responding on large files.",
            "Spreadsheet hangs every time I scroll.",
        ),
        (
            "{thing} locks up and I have to kill it.",
            "I open {thing} and it goes grey and says not responding.",
            "Can't work on {thing}, it hangs for minutes.",
            "As soon as I touch the sheet with all the sales in it, everything stalls.",
        ),
        "A broken add-in was loading with every file. Removed the add-in.",
        ("my workbook", "the budget sheet", "the Excel file"),
    ),
    Problem(
        "logged_out_often",
        "app",
        "session",
        (
            "The app logs me out every few minutes.",
            "I am logged out while I am still working.",
            "My session expires too quickly.",
        ),
        (
            "I keep having to sign in again and again all day.",
            "I step away for a coffee and {thing} has thrown me out.",
            "{thing} forgets who I am right in the middle of a form.",
            "It kicks me back to the start page every five minutes.",
        ),
        "The browser was set to delete cookies for our site. Added an exception.",
        ("the portal", "the website", "the system"),
    ),
    Problem(
        "search_no_results",
        "app",
        "search",
        (
            "Search returns no results in the app.",
            "The search box finds nothing, even for records that exist.",
            "Search results are empty since yesterday.",
        ),
        (
            "I type a customer's name in {thing} and it says there isn't one.",
            "I know the record is there but {thing} can't find it.",
            "Looking anything up in {thing} comes back empty.",
            "{thing} pretends we have no orders at all when I look for one.",
        ),
        "The search index had stopped updating. Rebuilt the index.",
        ("the portal", "the website", "the system"),
    ),
    Problem(
        "wrong_language",
        "app",
        "language",
        (
            "The app is in the wrong language.",
            "Menus are shown in German instead of English.",
            "The language changed after the update.",
        ),
        (
            "All the buttons in {thing} are suddenly in a foreign tongue.",
            "I can't read {thing} any more, it switched to French.",
            "How do I get {thing} back to English?",
            "Everything is in Spanish and I don't speak it.",
        ),
        "The profile's language had been reset. Set it back to English.",
        ("the portal", "the website", "the program"),
    ),
    Problem(
        "mobile_app_crash",
        "mobile",
        "mobile app",
        (
            "The mobile app crashes when I open it.",
            "Mobile app closes right after the start screen.",
            "The app on my phone keeps crashing.",
        ),
        (
            "I tap the icon and it disappears again straight away.",
            "On {thing} your program shuts itself after a second.",
            "It flashes up on {thing} and then I'm back at my home screen.",
            "I can't use it on {thing}, it quits before I can do anything.",
        ),
        "The installed version was too old for the phone's system. Updated the app.",
        ("my iPhone", "my Android", "my tablet"),
    ),
    Problem(
        "calls_forwarded",
        "phone",
        "desk phone",
        (
            "Calls to my desk phone go to someone else.",
            "My phone does not ring, calls are forwarded.",
            "All my calls are forwarded to a colleague.",
        ),
        (
            "People ring me and Tom picks up.",
            "{thing} stays quiet while my callers land on another desk.",
            "Customers say they reach the wrong person when they dial me.",
            "{thing} never rings, everything ends up at reception.",
        ),
        "Call forwarding was still on from the user's holiday. Turned it off.",
        ("my line", "my extension", "my landline"),
    ),
    Problem(
        "call_quality",
        "phone",
        "desk phone",
        (
            "Calls on my desk phone crackle.",
            "Bad sound quality on phone calls.",
            "The phone line is noisy and calls break up.",
        ),
        (
            "I only hear every other word on {thing}.",
            "{thing} hisses so loudly that customers give up.",
            "Voices sound like robots on {thing} when I talk to clients.",
            "There's a buzz on {thing} during every conversation.",
        ),
        "The cable between the handset and the phone was damaged. Replaced the cable.",
        ("my line", "my extension", "my landline"),
    ),
    Problem(
        "refund_not_received",
        "billing",
        "refund",
        (
            "We have not received our refund.",
            "The refund you promised is not on our account.",
            "Refund is still missing after two weeks.",
        ),
        (
            "You said the money would come back and it hasn't.",
            "Still waiting for {thing} you owe us.",
            "When will {thing} show up at our bank?",
            "We returned the licences last month and saw nothing since.",
        ),
        "The refund had gone to a closed card. Sent it again by bank transfer.",
        ("the credit", "the repayment", "the amount"),
    ),
    Problem(
        "tax_number_missing",
        "billing",
        "invoice",
        (
            "Our tax number is missing from the invoice.",
            "The invoice has no VAT number.",
            "Please add our tax ID to the invoice.",
        ),
        (
            "Our accountant can't book {thing} without the VAT details.",
            "{thing} needs our registration number for the tax office.",
            "You left off our fiscal ID, please send {thing} again.",
            "The authorities won't accept {thing} the way it is, a number is lacking.",
        ),
        "Added the tax number to the billing profile and issued the invoice again.",
        ("the bill", "your bill", "the document"),
    ),
    Problem(
        "user_limit",
        "account",
        "user limit",
        (
            "I cannot add a new user to our account.",
            "Adding a user fails because the user limit is reached.",
            "Error that we have no user seats left.",
        ),
        (
            "We hired someone and I can't create {thing}.",
            "It won't let me set up {thing}, it says we're at the maximum.",
            "I tried to invite a new coworker and was told to upgrade.",
            "There's no room for {thing} on our plan.",
        ),
        "All seats were in use. Removed two former employees, which freed two seats.",
        ("a login for her", "an account for the intern", "another person"),
    ),
    Problem(
        "antivirus_blocks",
        "security",
        "antivirus",
        (
            "The antivirus blocks our accounting program.",
            "Antivirus deleted a program I need.",
            "Security software says my program is a threat.",
        ),
        (
            "I can't start {thing}, a red warning says it's dangerous.",
            "{thing} got put in quarantine and I need it for work.",
            "My machine thinks {thing} is a virus.",
            "The protection thing keeps removing {thing} every time I install it.",
        ),
        "It was a false alarm. Checked the file and added it to the allowed list.",
        ("our payroll tool", "the label program", "the tax software"),
    ),
    Problem(
        "internet_slow",
        "network",
        "internet",
        (
            "The internet is very slow in the whole office.",
            "Internet speed is slow for everyone today.",
            "Web pages load slowly on all computers.",
        ),
        (
            "Every site takes ages, and it's the same for all of us.",
            "{thing} is crawling for the entire floor.",
            "Downloads that took a minute now need an hour, whoever tries.",
            "The whole team is waiting for {thing} to do something.",
        ),
        "The provider had a line fault. Reported it and switched the office to the backup line.",
        ("our connection", "the web", "the broadband"),
    ),
)

PROBLEMS = PRACTICE + TEST

# New tickets that no past ticket solves. Many share a subject with a problem
# above, which is what makes "nothing similar" hard to get right.
PRACTICE_NO_MATCH: tuple[str, ...] = (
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

TEST_NO_MATCH: tuple[str, ...] = (
    "Please order more toner for the second floor.",
    "Can the scanner save to a folder instead of email?",
    "I would like a left-handed mouse.",
    "How do I print my calendar for next week?",
    "Can we get a bigger table in the meeting room?",
    "Please put a screen in the small meeting room.",
    "Which webcam do you recommend for home working?",
    "Can I have a second USB port on my dock?",
    "How do I recall an email I sent by mistake?",
    "Can you turn this PDF into a Word document?",
    "How do I make a chart in my spreadsheet?",
    "Is there a course on spreadsheet formulas?",
    "Can the app have a dark mode?",
    "Please add a filter by country to the search page.",
    "Is the mobile app available for watches?",
    "Can you change the greeting on our phone line?",
    "I need a headset for my desk phone.",
    "How much does it cost to add ten more users?",
    "Can we pay the invoice in euros?",
    "Can you send me a copy of our contract?",
    "When does our antivirus licence end?",
    "Please install a design program on my computer.",
    "The lights in the hallway are flickering.",
    "My office chair is broken.",
    "The lift is stuck on the third floor.",
    "Can someone move my desk to the window?",
    "I lost my badge on the train.",
    "Please delete the account of a colleague who left.",
    "Can you translate our help page into Italian?",
    "What are your opening hours over the holidays?",
)

# Requests about things that also break. Nothing is wrong, so no past fix helps.
# The script combines each sentence with each thing. Practice and test share
# neither, so a method cannot learn the test sentences.
PRACTICE_REQUESTS: tuple[str, ...] = (
    "How much does a new {thing} cost?",
    "Please order a second {thing} for our team.",
    "Can I borrow a {thing} until Friday?",
    "Where do I find the manual for the {thing}?",
    "Who is allowed to use the {thing}?",
    "I would like to move the {thing} to another room.",
    "Is the {thing} still under warranty?",
    "Can someone show our new colleague how the {thing} works?",
)
PRACTICE_REQUEST_THINGS: tuple[str, ...] = (
    "printer",
    "laptop",
    "monitor",
    "desk phone",
    "projector",
    "card reader",
    "keyboard",
    "headset",
    "tablet",
    "label printer",
    "docking station",
    "door badge",
)
TEST_REQUESTS: tuple[str, ...] = (
    "Which {thing} do you recommend?",
    "We are opening a new office and need a {thing} there by May.",
    "May I take the {thing} home over the weekend?",
    "What is the serial number of our {thing}?",
    "Do we have a spare {thing} in storage?",
    "Please collect the old {thing} from my office.",
    "Could I swap my {thing} for a smaller one?",
    "How often is the {thing} cleaned?",
)
TEST_REQUEST_THINGS: tuple[str, ...] = (
    "scanner",
    "webcam",
    "mouse",
    "copy machine",
    "flash drive",
    "camera",
    "phone",
    "computer",
    "screen",
    "speaker",
    "router",
    "mobile phone",
)

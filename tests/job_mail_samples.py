"""Job mail shaped like what Greenhouse, Lever, Ashby and recruiters send, for tests."""

from __future__ import annotations

from datetime import datetime
from email.message import EmailMessage
from email.utils import format_datetime, make_msgid

from tests.fake_gmail import ME


def job_mail(sender: str, subject: str, body: str, *, sent: datetime, reply_to: str | None = None,
             html: str | None = None, headers: dict | None = None) -> EmailMessage:
    msg = EmailMessage()
    msg["From"] = sender
    msg["To"] = ME
    msg["Subject"] = subject
    msg["Date"] = format_datetime(sent)
    msg["Message-ID"] = make_msgid(domain="example.com")
    if reply_to:
        msg["Reply-To"] = reply_to
    for k, v in (headers or {}).items():
        msg[k] = v
    msg.set_content(body)
    if html:
        msg.add_alternative(html, subtype="html")
    return msg


def greenhouse_confirmation(sent, title="Senior Backend Engineer, Platform"):
    return job_mail(
        "Example Corp <no-reply@us.greenhouse-mail.io>", "Thank you for applying to Example Corp",
        f"Hi Willy,\n\nThanks for applying to Example Corp! Your application for the {title} role has been "
        "received and our team will review it. If your experience is a match, we'll be in touch about next "
        "steps.\n\nBest,\nExample Corp Recruiting", sent=sent)


def recruiter_invite(sent):
    return job_mail(
        "Jane Doe <jane.doe@examplecorp.com>", "Senior Backend Engineer, Platform - next steps",
        "Hi Willy,\n\nThanks for applying! I'd love to set up a 30 minute call to talk about the Senior Backend "
        "Engineer role. Could you send me your availability for next week?\n\nJane\n\n"
        "On Thu, Nov 5, 2026 at 9:00 AM Willy <me@gmail.com> wrote:\n> We'd love to offer more details\n",
        sent=sent)


def greenhouse_rejection(sent):
    return job_mail(
        "Example Corp <no-reply@us.greenhouse-mail.io>", "Your application to Example Corp",
        "Hi Willy,\n\nThank you for your interest in the Staff Infrastructure Engineer position. After careful "
        "review, we've decided to move forward with other candidates whose experience more closely matches "
        "our needs.\n\nhttps://job-boards.greenhouse.io/examplecorp/jobs/4412990\n", sent=sent)


def newsletter(sent):
    return job_mail("Example Corp <news@examplecorp.com>", "What's new at Example Corp",
                    "Our biggest launch yet. We're excited to offer you 20% off.", sent=sent,
                    headers={"List-Unsubscribe": "<mailto:unsubscribe@examplecorp.com>"})


def ats_unknown(sent):
    return job_mail("Example Corp <no-reply@us.greenhouse-mail.io>", "Please complete your profile",
                    "Hi Willy, please complete your candidate profile for Example Corp.", sent=sent)


def ashby_offer(sent, company="Orbit"):
    return job_mail(f"{company} Hiring <no-reply@ashbyhq.com>", f"Your offer from {company}",
                    f"Hi Willy,\n\nWe're delighted to extend you an offer to join {company}! Your offer letter is "
                    "attached.\n", sent=sent, reply_to="talent@orbit.dev")


def lithic_rejection(sent):
    """The real one (Nov 2026), which an earlier rule missed: "you were not selected", not "have not been"."""
    return job_mail(
        "Lithic Talent Acquisition <no-reply@ashbyhq.com>", "Your application to Lithic",
        "Hi Will,\nThank you for submitting an application for the Senior Software Engineer, Issuing position at "
        "Lithic. We really appreciate your interest in joining our company and are pleased that you decided to "
        "invest time and effort in applying for one of our positions.\nWe received quite a large number of "
        "applications and appreciate your patience during the application process. Unfortunately, you were not "
        "selected to the next stage of the hiring process, but we will hold onto your application for any future "
        "openings that you may be a good fit for.\nOnce again, thank you for your interest in working for Lithic. "
        "We wish you the best of luck in your search.\nKind Regards,\nLithic Talent Acquisition Team\n", sent=sent)


def life360_confirmation(sent):
    """The real one (Nov 2026), which an earlier rule read as an offer: its scam warning mentions a "formal offer"."""
    return job_mail(
        "Life360 <no-reply@life360.com>", "Thank you for your interest in Life360",
        "Hi Will,\nThank you for your interest in Life360! Your application has been received, and we will do our "
        "best to review it right away. If your application seems like a good fit for the Senior Software Engineer, "
        "Verticals (AI Native) position, we will get back in touch as soon as possible.\nShould you be chosen to "
        "move forward, please find attached a helpful interview guide to assist you in preparing for the process.\n"
        "Please note that we are receiving an overwhelming number of qualified applicants. If we are unable to move "
        "you forward in the process, it is not necessarily a reflection of your experience. Thank you for your "
        "understanding!\nRegards,\n\nLife360\nPlease note: Do not reply to this email. This email is sent from an "
        "unattended mailbox. Replies will not be read.\n\nWe're happy you're exploring opportunities with us, and we "
        "want that experience to be a safe one. Here are some tips on how to confirm you are dealing with a real "
        "Life360 recruiting professional.\nRecruiting Scams: What to know\nWe want to make sure you know how to "
        "recognize genuine communication from our team. Unfortunately, recruiting scams that impersonate real "
        "companies (including ours) have become more common.\nHere's how you'll always hear from us:\n\n"
        "* Emails come from an address ending in @life360.com.\n* Interviews are scheduled and conducted via Zoom, "
        "never through WhatsApp or text (you will receive text reminders for your interview, but it will never be "
        "conducted in this manner).\n* We will never ask you to pay for equipment, training, or processing fees.\n"
        "* We will never request your bank details or Social Security number before you've received and signed any "
        "formal offer.\n* Without pressure to act immediately or share personal/financial information urgently.\n\n"
        "You can also find more details on our Life360 careers page.\n", sent=sent)


def upstart_confirmation(sent):
    """The real one (Nov 12, 2026), which an earlier rule read as a rejection."""
    return job_mail(
        "Upstart Recruiting <no-reply@upstart.com>", "Thank you for applying",
        "Hi Will,\n\nThanks for applying to the Senior Software Engineer, Identity role at Upstart! We're excited "
        "about your interest in our mission to enable effortless credit based on true risk.\n\nWe receive a high "
        "volume of applications, and while our recruiting team carefully reviews each one, we're only able to reach "
        "out to candidates whose skills and experience align closely with the role. If that's the case, our "
        "recruiting team will be in touch!\n\nIn the meantime, we encourage you to learn more about Upstart's "
        "mission and set up job alerts on our Careers page to stay connected on future opportunities.\n\nThanks "
        "again for your interest in Upstart - we appreciate your time and look forward to the possibility of "
        "working together!\n\nBest,\nUpstart Recruiting\n", sent=sent)


def duckduckgo_confirmation(sent):
    """The real one, from Ashby (Nov 7, 2026), name changed."""
    return job_mail(
        "DuckDuckGo Hiring Team <no-reply@ashbyhq.com>", "Senior Backend Engineer - Confirmation of your application",
        "Hi Will,\n\nThanks for your interest in joining us here at DuckDuckGo. Now that you've submitted your info, "
        "our team will review your application.\n\nWe aim to make privacy simple, and the next steps are pretty "
        "simple, too: if you're a potential match for this role, we'll set up a time to chat. If we don't see a fit "
        "for this particular role, we'll still let you know. Keep an eye out for more from us soon.\n\n"
        "If you haven't already, read more about our hiring process here, and feel free to check out our blog to see "
        "what the rest of the team is up to.\n\nThanks,\nThe DuckDuckGo Team\n", sent=sent,
        html='<p>Hi Will,</p><p>Thanks for your interest in joining us here at DuckDuckGo. Now that you\'ve submitted '
             'your info, our team will review your application.</p><p>We aim to make privacy simple, and the next '
             'steps are pretty simple, too: if you\'re a potential match for this role, we\'ll set up a time to '
             'chat. If we don\'t see a fit for this particular role, we\'ll still let you know.</p><p>If you '
             'haven\'t already, read more about our hiring process <a href="https://duckduckgo.com/hiring">here</a>, '
             'and feel free to check out our <a href="https://spreadprivacy.com">blog</a>.</p>')

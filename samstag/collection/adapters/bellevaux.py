"""Official Cinéma Bellevaux weekly screening cards."""

import re
from datetime import date, timedelta
from urllib.parse import urljoin, urlparse

from samstag.domain.agenda import fold

from .bars import base_event
from .venues import MONTHS, clock, set_start, text


def parse_bellevaux(soup, url):
    events = []
    for card in soup.select(".block-default"):
        link = card.select_one(".block-default-header a[href]")
        if not link:
            continue
        detail = urljoin(url, link["href"])
        if urlparse(detail).hostname != urlparse(url).hostname:
            continue
        period = re.match(r"^/(\d{2})-(\d{2})-(\d{2})-(\d{2})-(\d{4})/", urlparse(detail).path)
        if not period:
            continue
        try:
            first = date(int(period[5]), int(period[2]), int(period[1]))
            last = date(int(period[5]), int(period[4]), int(period[3]))
            if not timedelta(0) <= last - first <= timedelta(days=7):
                continue  # ambiguous year boundary, not normalized by guessing
        except ValueError:
            continue
        schedule = fold(text(card, ".block-default-overtitle"))
        sessions = [(int(m[1]), int(m[2]), m[3]) for m in re.finditer(r"(\d{1,2})\.(\d{1,2})\s+a\s+(\d{1,2}:\d{2})", schedule)]
        for match in re.finditer(r"(\d{1,2})\s+(\w+)\s+a\s+(\d{1,2}:\d{2})", schedule):
            if match[2] in MONTHS:
                sessions.append((int(match[1]), MONTHS[match[2]], match[3]))
        # A bare weekday is unambiguous only within the explicitly dated
        # programme week; never use today's date or the film's release year.
        weekdays = {name: index for index, name in enumerate(("lu", "ma", "me", "je", "ve", "sa", "di"))}
        for match in re.finditer(r"\b(lu|ma|me|je|ve|sa|di)\.?\s+a\s+(\d{1,2}:\d{2})", schedule):
            days = [first + timedelta(days=i) for i in range((last - first).days + 1)
                    if (first + timedelta(days=i)).weekday() == weekdays[match[1]]]
            if len(days) == 1:
                sessions.append((days[0].day, days[0].month, match[2]))
        sessions = list(dict.fromkeys(sessions))
        for day_number, month, hour in sessions:
            try:
                day = date(first.year, month, day_number)
            except ValueError:
                continue
            if not first <= day <= last:
                continue
            event = base_event(text(card, "h3"), detail, url)
            if not event["title"]:
                continue
            event.update(location="Cinéma Bellevaux", municipality="Lausanne", event_kind="ScreeningEvent",
                         category="Cinéma", adapter="bellevaux-v1", series_id=detail,
                         date_basis="explicit programme-week URL + published session day/month or unique weekday")
            set_start(event, day, clock(hour))
            event["description"] = text(card, ".visible-xs")[:400]
            image = card.select_one(".block-default-img img[src]")
            event["image"] = urljoin(url, image["src"]) if image else ""
            events.append(event)
    return events

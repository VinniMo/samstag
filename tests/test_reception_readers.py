"""Regressions for agenda structures captured on 23 November 2026."""
import json
import unittest
from datetime import datetime

from bs4 import BeautifulSoup

from samstag.collection.adapters.venues import collect_dclub, parse_bellevaux
from samstag.domain import quality
from samstag.domain.agenda import TZ


class ReceptionReadersTest(unittest.TestCase):
    now = datetime(2026, 11, 23, 12, tzinfo=TZ)
    dclub_url = "https://dclub.ch/agenda/"

    def card(self, title="Soirée test", style="Électronique", rooms=("D! Club",), hour="23:00"):
        logos = "".join(f'<img class="venue" alt="{room}">' for room in rooms)
        return f'''<div class="row" data-ymd="20261126">
        <a class="row-link" aria-label="{title}" href="/soiree/test"></a>
        <span class="row-date">{logos}</span><span class="row-time">{hour}</span>
        <span class="row-title">Artiste test</span><span class="row-sub">{title}</span>
        <span class="badge style">{style}</span></div>'''

    def collect(self, html):
        def no_fetch(url):
            self.fail(f"Unexpected network request: {url}")
        return collect_dclub(BeautifulSoup(html, "lxml"), self.dclub_url, no_fetch).events

    def test_current_dclub_uses_published_title_date_room_and_doors_without_jsonld(self):
        [row] = self.collect(self.card())
        self.assertEqual((row["title"], row["date"], row["time"], row["location"]),
                         ("Soirée test", "2026-11-26", "23:00", "D! Club"))
        self.assertEqual(row["start_at"], "2026-11-26T23:00:00+01:00")
        self.assertEqual((row["event_kind"], row["time_role"]), ("ClubNight", "doors"))
        self.assertEqual(row["url"], "https://dclub.ch/soiree/test")
        self.assertEqual(quality.assess(row, self.dclub_url, self.now)["status"], "candidate")
        # The title and artist positions vary between styles on the new site.
        reversed_titles = self.card(style="Urbain").replace(
            '<span class="row-title">Artiste test</span><span class="row-sub">Soirée test</span>',
            '<span class="row-title">Soirée test</span><span class="row-sub">Artiste test</span>')
        self.assertEqual(self.collect(reversed_titles)[0]["title"], "Soirée test")
        blank = self.card(title="").replace("Artiste test", "")
        self.assertEqual(self.collect(blank), [])

    def test_current_dclub_does_not_publish_ambiguous_rooms_styles_or_live_doors(self):
        for rooms in [("ABC",), ("D! Club", "ABC"), ()]:
            with self.subTest(rooms=rooms):
                [row] = self.collect(self.card(rooms=rooms))
                self.assertEqual(quality.assess(row, self.dclub_url, self.now)["status"], "review")
        for style in ["Concert", "Humour", "Inconnu"]:
            with self.subTest(style=style):
                [row] = self.collect(self.card(style=style))
                self.assertEqual(row["time_role"], "doors")
                self.assertEqual(quality.assess(row, self.dclub_url, self.now)["status"], "review")
        [missing_time] = self.collect(self.card(hour=""))
        self.assertEqual(quality.assess(missing_time, self.dclub_url, self.now)["status"], "review")
        self.assertEqual(self.collect(self.card().replace('/soiree/test', 'https://example.test/soiree/test')), [])

    def test_current_dclub_keeps_cancellation_and_flags_conflicting_structured_time(self):
        data = {"@type": "MusicEvent", "name": "Soirée test", "url": "https://dclub.ch/soiree/test",
                "startDate": "2026-11-26T23:00:00+01:00", "eventStatus": "https://schema.org/EventCancelled"}
        def html():
            return self.card() + '<script type="application/ld+json">' + json.dumps(data) + '</script>'
        [row] = self.collect(html())
        self.assertEqual(quality.assess(row, self.dclub_url, self.now)["reason"], "cancelled")
        data.update(eventStatus="https://schema.org/EventScheduled", startDate="2026-11-27T23:00:00+01:00")
        [row] = self.collect(html())
        self.assertEqual(quality.assess(row, self.dclub_url, self.now)["reason"], "conflicting_published_dates")

    def cinema(self, schedule, period="18-11-24-11-2026"):
        html = f'''<div class="block-default"><div class="block-default-overtitle">{schedule}</div>
        <div class="block-default-header"><a href="/{period}/film"><h3>Film test</h3></a>
        <span class="visible-xs">Réalisation 1971</span></div></div>'''
        return parse_bellevaux(BeautifulSoup(html, "lxml"), "https://www.cinemabellevaux.ch/")

    def test_bellevaux_weekdays_use_unique_dates_from_explicit_programme_week(self):
        rows = self.cinema("Lu à 18:45 | Ma à 20:45")
        self.assertEqual([(r["date"], r["time"]) for r in rows],
                         [("2026-11-23", "18:45"), ("2026-11-24", "20:45")])
        self.assertEqual(rows[0]["start_at"], "2026-11-23T18:45:00+01:00")
        [cross_month] = self.cinema("Ma à 18:15", "25-11-01-12-2026")
        self.assertEqual(cross_month["date"], "2026-12-01")
        self.assertEqual(self.cinema("Lu à 18:45", "18-11-24-11"), [])
        self.assertEqual(self.cinema("Lu à 18:45", "23-11-30-11-2026"), [])
        self.assertEqual(self.cinema("Prochaines dates dès mercredi 25 novembre"), [])
        self.assertEqual(self.cinema("Lu à 25:99")[0]["time"], "")

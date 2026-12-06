"""Check source aggregation, gaps, controls and older atlas modules."""
import calendar
import csv
import io
import os
from datetime import date, timedelta
from playwright.sync_api import sync_playwright
from climate import FUNCS, ROOT, read_snapshot, series


def sample(year, element, values, missing=False):
    output = io.StringIO()
    writer = csv.writer(output)
    writer.writerow(['STATION','ELEMENT','TIMEFUNC','DT','VALUE','FLAG','QUALITY'])
    for i in range(365 + calendar.isleap(year)):
        day = date(year, 1, 1) + timedelta(days=i)
        writer.writerow(['test',element,FUNCS[element],day,values[i % len(values)],'',
                         3 if missing and i == 2 else 0])
    return output.getvalue()


def fixture(element, values):
    complete = sample(2000, element, values)
    incomplete = sample(2001, element, values, missing=True).split('\n', 1)[1]
    result = series((complete+incomplete).encode(), 'test', element)
    assert result[1] == {'year': 2001, 'n': 364}
    return result[0]


assert fixture('TMA', [30, 29.9])['hot'] == 183
assert fixture('TMI', [0, -0.1])['frost'] == 183
assert fixture('SRA', [0, 0.1])['rain'] == 18.3
assert fixture('T', [0, 2])['avg'] == 1
assert fixture('TMA', [30, 30])['date'] == '2000-01-01'
datasets = read_snapshot()['stations']
with sync_playwright() as pw:
    browser = pw.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH'), args=['--no-sandbox'])
    for width in (1280, 390):
        page = browser.new_page(viewport={'width': width, 'height': 850})
        page.context.set_offline(True)
        errors = []
        page.on('pageerror', lambda e: errors.append(str(e)))
        page.goto((ROOT/'public/index.html').as_uri())
        for lang in ('cs','de'):
            page.locator('#'+lang).click()
            assert page.locator('html').get_attribute('lang') == lang
            for station, elements in datasets.items():
                page.select_option('#cx-station', station)
                for key, group in {'rain':'SRA','wet':'SRA','avg':'T','high':'TMA','low':'TMI','frost':'TMI','hot':'TMA'}.items():
                    if group not in elements:
                        continue
                    page.select_option('#cx-metric',key)
                    rows = elements[group]
                    assert page.locator('#cx-chart circle').count() == sum(key in r for r in rows)
                    assert page.locator('#cx-rows tr').count() == len(rows)
                    page.locator('#cx-year').focus()
                    page.keyboard.press('End')
                    assert str(rows[-1]['year']) in page.inner_text('#cx-caption')
                    page.keyboard.press('Home')
                    assert str(rows[0]['year']) in page.inner_text('#cx-caption')
                    assert (page.inner_text('#cx-value') == '—') == (key not in rows[0])
                    assert page.locator('#cx-source a').first.get_attribute('href').endswith(group+'.csv')
            page.locator('#tabs button').nth(1).click()
            assert page.locator('#chart circle').count() == 11
            page.locator('#tabs button').nth(0).click()
            assert page.locator('#chart circle').count() == 15
            assert page.locator('#streetlist .streetrow').count() == 83
            assert page.locator('#partlist div').count() == 8
            page.locator('#histonly').check()
            assert page.locator('#streetlist .streetrow').count() == 39
            page.locator('#histonly').uncheck()
            assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
        assert not errors, errors
        page.close()
    browser.close()
print('PASS: thresholds, leap year, missing days, extrema, offline desktop/mobile CZ/DE, climate, demography and street registry')

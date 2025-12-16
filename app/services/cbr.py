import httpx
import xml.etree.ElementTree as ET

async def fetch_cbr():
    async with httpx.AsyncClient(timeout=10) as client:
        r = await client.get("https://www.cbr.ru/scripts/XML_daily.asp")
        r.raise_for_status()

    tree = ET.fromstring(r.text)
    rates = {}

    for v in tree.findall("Valute"):
        code = v.findtext("CharCode")
        if code in ("USD", "EUR", "CNY", "GBP"):
            nominal = int(v.findtext("Nominal"))
            value = float(v.findtext("Value").replace(",", "."))
            rates[code] = value / nominal

    return rates

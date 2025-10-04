import requests

def get_exchange_rates(base_currency="USD"):

    try:
        url = f"https://api.exchangerate-api.com/v4/latest/{base_currency}"
        response = requests.get(url)
        response.raise_for_status()
        data = response.json()
        return data["rates"]
    except requests.exceptions.RequestException as e:
        print("❌ Network error:", e)
        return None
    except KeyError:
        print("❌ Unexpected response structure from API.")
        return None


def convert_currency(amount, from_currency, to_currency):
    """Convert amount from one currency to another using live exchange rates."""
    rates = get_exchange_rates(from_currency.upper())
    if rates is None:
        return None

    if to_currency.upper() not in rates:
        print(f"❌ Error: Currency '{to_currency}' not supported.")
        return None

    converted_amount = amount * rates[to_currency.upper()]
    return converted_amount


if __name__ == "__main__":
    print("💱  Convert Currency 💱")
    try:
        amount = float(input("Enter amount: "))
        from_currency = input("Enter source currency (e.g., USD, INR, EUR): ").upper()
        to_currency = input("Enter target currency (e.g., USD, INR, EUR): ").upper()

        result = convert_currency(amount, from_currency, to_currency)
        if result is not None:
            print(f"\n✅ {amount:.2f} {from_currency} = {result:.2f} {to_currency}")
    except ValueError:
        print("❌ Invalid amount. Please enter a number.")

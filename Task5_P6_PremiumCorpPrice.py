def filter_premium_crops(prices):
    premium_crops = []

    # Filter prices above the premium threshold
    for price in prices:
        if price > 2000:
            premium_crops.append(price)

    print(f"Premium Crops: {premium_crops}")


# Example usage
crop_prices = [1500, 2500, 1800, 3200, 2000]
filter_premium_crops(crop_prices)
def get_catalog_report():
    # Mock temporário — vamos trocar depois pelos dados reais do iFood
    report = {
        "total_items": 120,
        "paused_items": 8,
        "active_items": 112,
        "most_paused": ["X-Burger", "Pizza Calabresa"],
        "generated_at": "2025-10-25"
    }
    return report

# FUNCTION: FORMAT DATE TO LABEL
def format_date_to_label(value):

    # FORMAT TO LABEL
    label_date = f"{value.day}. {value.strftime('%B')} {value.year}"

    # RETURN
    return label_date


# FORMAT DATE TO ISO
def format_date_to_iso(value):

    # FORMAT TO ISO
    iso_date = value.isoformat()

    # RETURN
    return iso_date

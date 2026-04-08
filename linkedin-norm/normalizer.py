import os
import json

INPUT_FOLDER = "input"
OUTPUT_FOLDER = "output"


# =========================
# Helper Functions
# =========================

def clean_string(value):
    if not value:
        return ""
    return " ".join(str(value).strip().split())


def safe_list(value):
    return value if isinstance(value, list) else []


# =========================
# Normalize Profile
# =========================

def normalize_profile(data):
    # Basic fields
    first_name = clean_string(data.get("first_name"))
    last_name = clean_string(data.get("last_name"))
    full_name = clean_string(data.get("full_name"))

    # Fix names
    if not full_name:
        full_name = (first_name + " " + last_name).strip()

    if not first_name and full_name:
        parts = full_name.split(" ")
        first_name = parts[0] if parts else ""
        last_name = parts[-1] if len(parts) > 1 else ""

    # Public ID + URL
    public_id = clean_string(data.get("public_identifier"))
    linkedin_url = clean_string(data.get("linkedin_url"))

    if not linkedin_url and public_id:
        linkedin_url = f"https://www.linkedin.com/in/{public_id}/"

    # Other fields
    headline = clean_string(data.get("headline"))
    summary = clean_string(data.get("summary"))
    location = clean_string(data.get("location_name"))

    # =========================
    # Positions
    # =========================
    raw_positions = safe_list(data.get("positions"))
    positions = []

    current_role_title = ""
    company_name = ""

    for pos in raw_positions:
        title = clean_string(pos.get("title") if pos else "")
        company = clean_string(pos.get("company_name") if pos else "")
        loc = clean_string(pos.get("location") if pos else "")

        positions.append({
            "title": title,
            "company_name": company,
            "location": loc
        })

        end = pos.get("date_range", {}).get("end") if pos else None

        if (end is None) and not current_role_title:
            current_role_title = title
            company_name = company

    # =========================
    # Educations
    # =========================
    raw_edu = safe_list(data.get("educations"))
    educations = []

    for edu in raw_edu:
        educations.append({
            "school_name": clean_string(edu.get("school_name") if edu else ""),
            "degree_name": clean_string(edu.get("degree_name") if edu else ""),
            "field_of_study": clean_string(edu.get("field_of_study") if edu else "")
        })

    # =========================
    # Profile Text
    # =========================
    text_parts = [
        headline,
        summary,
        location,
        first_name,
        last_name
    ]

    for p in positions:
        text_parts.extend([p["title"], p["company_name"], p["location"]])

    for e in educations:
        text_parts.extend([e["school_name"], e["degree_name"], e["field_of_study"]])

    profile_text = " ".join(text_parts).lower()

    # =========================
    # Final Output
    # =========================
    return {
        "public_identifier": public_id,
        "linkedin_url": linkedin_url,
        "first_name": first_name,
        "last_name": last_name,
        "full_name": full_name,
        "headline": headline,
        "current_role_title": current_role_title,
        "company_name": company_name,
        "location_name": location,
        "summary": summary,
        "positions": positions,
        "educations": educations,
        "profile_text": profile_text
    }


# =========================
# File Handling
# =========================

def read_json_files():
    if not os.path.exists(INPUT_FOLDER):
        print("❌ Input folder not found")
        return []

    files = os.listdir(INPUT_FOLDER)

    result = []
    for file in files:
        if file.endswith(".json"):
            try:
                path = os.path.join(INPUT_FOLDER, file)
                with open(path, "r", encoding="utf-8") as f:
                    data = json.load(f)
                result.append((file, data))
            except Exception as e:
                print(f"⚠️ Error reading {file}: {e}")

    return result


def save_output(filename, data):
    if not os.path.exists(OUTPUT_FOLDER):
        os.makedirs(OUTPUT_FOLDER)

    path = os.path.join(OUTPUT_FOLDER, filename)

    try:
        with open(path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2)
        print(f"✅ Saved: {filename}")
    except Exception as e:
        print(f"❌ Error saving {filename}: {e}")


# =========================
# Main
# =========================

def main():
    print("🚀 Starting normalization...")

    files = read_json_files()

    if not files:
        print("⚠️ No JSON files found")
        return

    for filename, data in files:
        try:
            normalized = normalize_profile(data)
            save_output(filename, normalized)
        except Exception as e:
            print(f"❌ Error processing {filename}: {e}")

    print("🎉 Done!")


if __name__ == "__main__":
    main()
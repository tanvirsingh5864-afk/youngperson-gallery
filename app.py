import streamlit as st
from pathlib import Path
import json
# ==================================================
# SECTION 1: IMPORTS AND CONFIGURATION
# ==================================================

st.set_page_config(
    page_title="youngPerson's Gallery",
    page_icon="◈",
    layout="wide"
)


# ==================================================
# SECTION 2: GLOBAL WEBSITE DESIGN
# ==================================================

st.markdown(
    "<style>"
    "@import url('https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@400;500;600;700&family=Montserrat:wght@300;400;500;600&display=swap');"

    ".stApp {background-color:#080808;color:#FFFFFF;}"
    "header[data-testid='stHeader'] {background-color:#080808;}"
    ".block-container {max-width:1400px;padding-top:3rem;padding-bottom:2rem;}"

    "h1,h2,h3 {"
    "font-family:'Cormorant Garamond',serif !important;"
    "background:linear-gradient(110deg,#80652C,#D8C58A,#FFF2C2,#B99A50,#F5E5AC,#9C7936,#E8D49B);"
    "-webkit-background-clip:text;"
    "-webkit-text-fill-color:transparent;"
    "font-weight:500 !important;"
    "}"

    "p {font-family:'Montserrat',sans-serif !important;color:#FFFFFF !important;font-weight:300;line-height:1.9;}"
    "label {font-family:'Montserrat',sans-serif !important;color:#FFFFFF !important;}"
    "[data-testid='stCaptionContainer'] p {color:#999999 !important;-webkit-text-fill-color:#999999 !important;font-size:11px;letter-spacing:1px;}"

    ".stTabs [data-baseweb='tab-list'] {gap:35px;background:transparent;}"
    ".stTabs [data-baseweb='tab'] {background:transparent;color:#FFFFFF;font-family:'Montserrat',sans-serif;font-size:11px;letter-spacing:3px;}"
    ".stTabs [aria-selected='true'] {color:#D8C58A !important;}"
    ".stTabs [data-baseweb='tab-highlight'] {background-color:#C7A75D;}"

    "div[data-testid='stVerticalBlockBorderWrapper'] {background-color:#11100D;border:1px solid #51442B;border-radius:2px;padding:25px;transition:all 0.3s ease;}"
    "div[data-testid='stVerticalBlockBorderWrapper']:hover {border-color:#C6A45C;background-color:#17140E;}"

    "hr {border-color:#403A2B;}"
    "#MainMenu {visibility:hidden;}"
    "footer {visibility:hidden;}"

    ".stSelectbox div[data-baseweb='select'] {background-color:#11100D;border-color:#80652C;}"
    ".stSelectbox div[data-baseweb='select'] * {color:#FFFFFF !important;}"

    "a {color:#D8C58A !important;}"
    "a:hover {color:#FFF2C2 !important;}"

    "</style>",
    unsafe_allow_html=True
)


# ==================================================
# SECTION 3: WEBSITE HEADER
# ==================================================

st.markdown(
    "<h1 style='text-align:center;font-size:65px;letter-spacing:2px;margin-bottom:0;'>"
    "youngPerson's Gallery"
    "</h1>"
    "<p style='text-align:center;font-size:10px;letter-spacing:6px;color:#B5A77F !important;'>"
    "A STUDY OF MOMENTS & PERSPECTIVES"
    "</p>",
    unsafe_allow_html=True
)

st.write("")
st.divider()


# ==================================================
# SECTION 4: WEBSITE NAVIGATION
# ==================================================

home, gallery, favourites_tab, about = st.tabs([
    "HOME",
    "THE COLLECTION",
    "FAVOURITES",
    "ABOUT"
])


# ==================================================
# SECTION 5: HOMEPAGE
# ==================================================

with home:

    featured_directory = Path(__file__).parent / "photos" / "featured"
    featured_directory.mkdir(parents=True, exist_ok=True)

    st.write("")
    st.write("")

    st.markdown(
        "<p style='font-size:11px;letter-spacing:5px;color:#C7A75D !important;'>"
        "THE ART OF OBSERVATION"
        "</p>"
        "<h1 style='font-size:65px;line-height:1.05;margin-top:10px;'>"
        "The World,<br>Through My Lens."
        "</h1>"
        "<p style='font-size:15px;max-width:650px;'>"
        "An evolving collection of places, architecture, nature and moments captured through my perspective."
        "</p>",
        unsafe_allow_html=True
    )

    st.write("")
    st.divider()

    st.markdown(
        "<p style='font-size:11px;letter-spacing:5px;color:#C7A75D !important;'>"
        "SELECTED WORKS"
        "</p>"
        "<h1 style='font-size:45px;'>Featured Photography</h1>"
        "<p>A selection of photographs from my visual collection.</p>",
        unsafe_allow_html=True
    )

    featured_images = sorted([
        image for image in featured_directory.iterdir()
        if image.suffix.lower() in [".jpg", ".jpeg", ".png", ".webp"]
    ])

    if featured_images:

        columns = st.columns(3)

        for index, image_path in enumerate(featured_images):

            with columns[index % 3]:

                st.image(
                    str(image_path),
                    width="stretch"
                )

                st.caption(
                    image_path.stem.replace("_", " ").title()
                )

    else:

        st.caption("FEATURED PHOTOGRAPHS WILL APPEAR HERE")

    st.write("")
    st.divider()

    st.markdown(
        "<p style='font-size:11px;letter-spacing:5px;color:#C7A75D !important;'>"
        "EXPLORE THE COLLECTION"
        "</p>",
        unsafe_allow_html=True
    )

    categories = [
        ("01", "NATURE", "The beauty of the natural world."),
        ("02", "ARCHITECTURE", "Structures, geometry and details."),
        ("03", "CULTURE", "Heritage, traditions and places."),
        ("04", "LANDSCAPES", "Scenic views and surroundings."),
        ("05", "URBAN", "Cities, streets and everyday life."),
        ("06", "RANDOMS", "Unplanned moments and perspectives.")
    ]

    col1, col2, col3 = st.columns(3)

    columns = [col1, col2, col3]

    for i, (number, name, description) in enumerate(categories):

        with columns[i % 3]:

            with st.container(border=True):

                st.caption(number)

                st.markdown(
                    f"<h2 style='font-size:30px;'>{name}</h2>",
                    unsafe_allow_html=True
                )

                st.write(description)

    st.write("")
    st.divider()

    st.markdown(
        "<h2 style='font-size:40px;'>Every frame holds a story.</h2>"
        "<p>Every place has a perspective. Every moment has something worth remembering.</p>",
        unsafe_allow_html=True
    )


# ==================================================
# SECTION 6: PHOTOGRAPHY GALLERY
# ==================================================

with gallery:

    photos_directory = Path(__file__).parent / "photos"

    categories = {
        "NATURE": "nature",
        "ARCHITECTURE": "architecture",
        "CULTURE": "culture",
        "LANDSCAPES": "landscapes",
        "URBAN": "urban",
        "RANDOMS": "randoms"
    }

    for folder in categories.values():
        (photos_directory / folder).mkdir(parents=True, exist_ok=True)

    st.write("")

    st.markdown(
        "<p style='font-size:11px;letter-spacing:5px;color:#C7A75D !important;'>"
        "A VISUAL ARCHIVE"
        "</p>"
        "<h1 style='font-size:60px;'>The Collection.</h1>"
        "<p>Explore moments, places and perspectives.</p>",
        unsafe_allow_html=True
    )

    st.write("")

    category_counts = {}

    for category, folder in categories.items():
        category_path = photos_directory / folder

        category_counts[category] = len([
            file for file in category_path.iterdir()
            if file.suffix.lower() in [".jpg", ".jpeg", ".png", ".webp"]
        ])

    selected_category = st.selectbox(
        "SELECT COLLECTION",
        list(categories.keys()),
        format_func=lambda category: f"{category} ({category_counts[category]})"
    )

    search_term = st.text_input(
        "SEARCH PHOTOGRAPHS",
        placeholder="Search by photograph name..."
    )

    sort_order = st.selectbox(
        "SORT PHOTOGRAPHS",
        ["Newest First", "Oldest First", "Name (A-Z)", "Name (Z-A)"]
    )

    favourite_filter = st.selectbox(
        "PHOTOGRAPH COLLECTION",
        ["All Photographs", "Favourites Only"]
    )

    favourites_path = photos_directory / "favourites.json"

    if favourites_path.exists():
        with open(favourites_path, "r", encoding="utf-8") as file:
            favourites = json.load(file)
    else:
        favourites = []

    folder_path = photos_directory / categories[selected_category]

    image_files = [
        file for file in folder_path.iterdir()
        if file.suffix.lower() in [".jpg", ".jpeg", ".png", ".webp"]
    ]

    if search_term:
        image_files = [
            file for file in image_files
            if search_term.lower() in file.stem.lower()
        ]

    if favourite_filter == "Favourites Only":
        image_files = [
            file for file in image_files
            if str(file.relative_to(photos_directory)) in favourites
        ]

    if sort_order == "Newest First":
        image_files.sort(key=lambda file: file.stat().st_mtime, reverse=True)

    elif sort_order == "Oldest First":
        image_files.sort(key=lambda file: file.stat().st_mtime)

    elif sort_order == "Name (A-Z)":
        image_files.sort(key=lambda file: file.name.lower())

    elif sort_order == "Name (Z-A)":
        image_files.sort(key=lambda file: file.name.lower(), reverse=True)

    st.caption(f"{len(image_files)} PHOTOGRAPHS FOUND")

    page_size = 9
    total_pages = max(1, (len(image_files) + page_size - 1) // page_size)

    selected_page = st.selectbox(
        "SELECT PAGE",
        range(1, total_pages + 1),
        format_func=lambda page: f"PAGE {page} OF {total_pages}"
    )

    start_index = (selected_page - 1) * page_size
    end_index = start_index + page_size

    page_images = image_files[start_index:end_index]

    descriptions_path = photos_directory / "descriptions.json"

    if descriptions_path.exists():
        with open(descriptions_path, "r", encoding="utf-8") as file:
            descriptions = json.load(file)
    else:
        descriptions = {}

    @st.dialog("PHOTOGRAPH")
    def show_photograph(image_path):

        st.image(str(image_path), width="stretch")

        st.markdown(
            f"<h2>{image_path.stem.replace('_', ' ').title()}</h2>",
            unsafe_allow_html=True
        )

        description = descriptions.get(image_path.name, "")

        if description:
            st.write(description)

        if st.button("CLOSE"):
            del st.session_state.selected_photo
            st.rerun()

    if page_images:

        columns = st.columns(3)

        for index, image_path in enumerate(page_images):

            with columns[index % 3]:

                relative_path = str(image_path.relative_to(photos_directory))

                st.image(str(image_path), width="stretch")

                st.caption(
                    image_path.stem.replace("_", " ").title()
                )

                if relative_path in favourites:
                    favourite_label = "♥ REMOVE FAVOURITE"
                else:
                    favourite_label = "♡ ADD TO FAVOURITES"

                if st.button(
                    favourite_label,
                    key=f"fav_{relative_path}"
                ):

                    if relative_path in favourites:
                        favourites.remove(relative_path)
                    else:
                        favourites.append(relative_path)

                    with open(favourites_path, "w", encoding="utf-8") as file:
                        json.dump(favourites, file, indent=4)

                    st.rerun()

                if st.button(
                    "VIEW PHOTOGRAPH",
                    key=f"view_{relative_path}"
                ):
                    st.session_state.selected_photo = str(image_path)

        if "selected_photo" in st.session_state:
            show_photograph(
                Path(st.session_state.selected_photo)
            )

    else:
        st.caption("NO MATCHING PHOTOGRAPHS FOUND")

with favourites_tab:

    photos_directory = Path(__file__).parent / "photos"
    favourites_path = photos_directory / "favourites.json"

    st.write("")

    st.markdown(
        "<p style='font-size:11px;letter-spacing:5px;color:#C7A75D !important;'>"
        "PERSONAL SELECTION"
        "</p>"
        "<h1 style='font-size:60px;'>The Favourites.</h1>"
        "<p>Some moments deserve a place of their own.</p>",
        unsafe_allow_html=True
    )

    st.write("")

    if favourites_path.exists():
        with open(favourites_path, "r", encoding="utf-8") as file:
            favourites = json.load(file)
    else:
        favourites = []

    favourite_images = []

    for relative_path in favourites:
        image_path = photos_directory / relative_path

        if image_path.exists():
            favourite_images.append(image_path)

    st.caption(f"{len(favourite_images)} FAVOURITE PHOTOGRAPHS")

    page_size = 9
    total_pages = max(1, (len(favourite_images) + page_size - 1) // page_size)

    selected_page = st.selectbox(
        "SELECT PAGE",
        range(1, total_pages + 1),
        format_func=lambda page: f"PAGE {page} OF {total_pages}",
        key="favourites_page"
    )

    start_index = (selected_page - 1) * page_size
    end_index = start_index + page_size

    page_images = favourite_images[start_index:end_index]

    if page_images:

        columns = st.columns(3)

        for index, image_path in enumerate(page_images):

            with columns[index % 3]:

                st.image(str(image_path), width="stretch")

                st.caption(
                    image_path.stem.replace("_", " ").title()
                )

                if st.button(
                    "VIEW PHOTOGRAPH",
                    key=f"favourite_view_{selected_page}_{index}"
                ):
                    st.session_state.selected_favourite = str(image_path)

                if st.button(
                    "REMOVE FROM FAVOURITES",
                    key=f"remove_favourite_{selected_page}_{index}"
                ):
                    relative_path = str(image_path.relative_to(photos_directory))

                    favourites.remove(relative_path)

                    with open(favourites_path, "w", encoding="utf-8") as file:
                        json.dump(favourites, file, indent=4)

                    st.rerun()

        if "selected_favourite" in st.session_state:

            @st.dialog("PHOTOGRAPH")
            def show_favourite(image_path):

                st.image(str(image_path), width="stretch")

                st.markdown(
                    f"<h2>{image_path.stem.replace('_', ' ').title()}</h2>",
                    unsafe_allow_html=True
                )

                descriptions_path = photos_directory / "descriptions.json"

                if descriptions_path.exists():
                    with open(descriptions_path, "r", encoding="utf-8") as file:
                        descriptions = json.load(file)

                    description = descriptions.get(image_path.name, "")

                    if description:
                        st.write(description)

                if st.button("CLOSE"):
                    del st.session_state.selected_favourite
                    st.rerun()

            show_favourite(
                Path(st.session_state.selected_favourite)
            )

    else:
        st.caption("NO FAVOURITES ADDED YET.")


# ==================================================
# SECTION 7: ABOUT SECTION
# ==================================================

with about:

    st.write("")
    st.write("")

    st.markdown(
        "<p style='font-size:11px;letter-spacing:5px;color:#C7A75D !important;'>"
        "BEHIND THE LENS"
        "</p>"
        "<h1 style='font-size:65px;'>The Person Behind<br>The Perspective.</h1>"
        "<p style='font-size:16px;max-width:700px;'>"
        "A personal space dedicated to observing the world, "
        "capturing meaningful moments and exploring different perspectives "
        "through photography."
        "</p>",
        unsafe_allow_html=True
    )

    st.write("")
    st.divider()

    st.markdown(
        "<h2 style='font-size:38px;'>My Approach</h2>"
        "<p style='max-width:750px;'>"
        "From the details of architecture to the beauty of nature, "
        "I enjoy finding interesting compositions, textures, lighting "
        "and perspectives in everyday surroundings."
        "</p>",
        unsafe_allow_html=True
    )

    st.write("")
    st.divider()

    st.markdown(
        "<h2 style='font-size:38px;'>What I Explore</h2>",
        unsafe_allow_html=True
    )

    interests = [
        "Nature & Landscapes",
        "Architecture & Structures",
        "Culture & Heritage",
        "Street & Urban Photography",
        "Details & Textures"
    ]

    for interest in interests:
        st.markdown(
            f"<p style='font-size:15px;'>— {interest}</p>",
            unsafe_allow_html=True
        )

    st.write("")
    st.divider()

    st.markdown(
        "<h2 style='font-size:38px;'>Let's Connect.</h2>"
        "<p>Explore more of my photography on Instagram.</p>",
        unsafe_allow_html=True
    )

    st.markdown(
        "[INSTAGRAM — @youngperson2032](https://www.instagram.com/youngperson2032/)"
    )


# ==================================================
# SECTION 9: FUTURE FEATURES
# ==================================================

# All new independent features will be developed below.
# Existing working sections will remain untouched.
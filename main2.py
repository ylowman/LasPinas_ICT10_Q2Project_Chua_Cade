from pyscript import document

def show_club_info(event):
    club = document.querySelector("#club-select").value
    info_box = document.querySelector("#club-info")

    # Default message
    info = "No information available."

    if club == "Robotics Club":
        info = (
            "Robotics Club\n"
            "Description: Design, build, and program robots for competitions.\n"
            "Meeting Time: Every Tuesday 3:45–5:30 PM\n"
            "Location: Computer Lab\n"
            "Advisor: Ms. Pasco\n"
            "Number of Members: 18\n"
            "Category: Academic"
        )
    else:
        if club == "Art Club":
            info = (
                "Art Club\n"
                "Description: Explore drawing, painting, and creative media.\n"
                "Meeting Time: Every Thursday 4:00–5:00 PM\n"
                "Location: Art Room\n"
                "Advisor: Mr. Cruz\n"
                "Number of Members: 22\n"
                "Category: Creative"
            )
        else:
            if club == "Music Club":
                info = (
                    "Music Club\n"
                    "Description: Practice instruments and perform at school events.\n"
                    "Meeting Time: Every Friday 3:30–5:00 PM\n"
                    "Location: Music Room\n"
                    "Advisor: Ms. Santos\n"
                    "Number of Members: 15\n"
                    "Category: Performing Arts"
                )

    info_box.innerText = info


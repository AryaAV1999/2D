import xml.etree.ElementTree as ET

pcb_data = {
    "board": {"width": 300, "height": 200},
    "components": [
        {"id": "R1", "type": "Resistor", "a": 90, "b": 10, "wi": 20, "he": 8, "no_of_pins": 2},
        {"id": "B", "type": "Battery", "a": 25, "b": 50, "wi": 18, "he": 30, "no_of_pins": 2},
        {"id": "D", "type": "LED", "a": 80, "b": 65, "wi": 10, "he": 24, "no_of_pins": 2},
        {"id": "C1", "type": "Capacitor", "a": 200, "b": 80, "wi": 12, "he": 28, "no_of_pins": 2},
    ],

     "nets": [
        {"name":"Net_B_R1",  "from":"B",  "from_pin":1, "to":"R1", "to_pin":1},
        {"name":"Net_R1_C1", "from":"R1", "from_pin":2, "to":"C1", "to_pin":1},
        {"name":"Net_C1_B",  "from":"C1", "from_pin":2, "to":"B",  "to_pin":2},
        {"name":"Net_R1_LED","from":"R1", "from_pin":2, "to":"D",  "to_pin":1},
        {"name":"Net_LED_B", "from":"D",  "from_pin":2, "to":"B",  "to_pin":2},
    ]
}


def draw_pad(parent,x,y):

    ET.SubElement(
        parent,
        "circle",
        cx=str(x),
        cy=str(y),
        r="4",
        fill="#FFD54F",
        stroke="black",
        **{"stroke-width":"1"}
    )

    ET.SubElement(
        parent,
        "circle",
        cx=str(x),
        cy=str(y),
        r="1.5",
        fill="black"
    )


# PCB SVG
def create_pcb_2d_svg(data):

    bw=data["board"]["width"]
    bh=data["board"]["height"]

    svg=ET.Element("svg",xmlns="http://www.w3.org/2000/svg",width=str(bw+40),height=str(bh+40),viewBox=f"0 0 {bw+40} {bh+40}")

    style=ET.SubElement(svg,"style")

    style.text = """
        .board{ fill: #0A6B2D; stroke: #1A1A1A; stroke-width: 4;}
        .trace{ stroke: #D18B2E; stroke-width: 4; fill: none; stroke-linejoin: round; stroke-linecap: round;}
        .label{ fill: white; font-size: 9px; font-family: Arial; font-weight: bold; text-anchor: middle;}
        .outline{ fill: none; stroke: white; stroke-width: 1;}
        .resistor{ fill: #404040; stroke: white; stroke-width: 1; }
        .battery{ fill: #222; stroke: white; stroke-width: 1; }
        .led{ fill: #DD2222; stroke: white; stroke-width: 1; }
        .capacitor{ fill: #1976D2; stroke: white; stroke-width: 1; }"""


    ET.SubElement(svg, "rect", x="20", y="20", width=str(bw), height=str(bh), rx="8", ry="8", attrib={"class":"board"})

# Fixing holes

    holes=[
        (30,30),
        (bw+10,30),
        (30,bh+10),
        (bw+10,bh+10)
    ]

    for x,y in holes:

        ET.SubElement(
            svg,
            "circle",
            cx=str(x),
            cy=str(y),
            r="7",
            fill="#FFD54F"
        )

        ET.SubElement(
            svg,
            "circle",
            cx=str(x),
            cy=str(y),
            r="3",
            fill="black"
        )


    comp_lookup={}

    for comp in data["components"]:

        cx=comp["a"]+20
        cy=comp["b"]+20

        w=comp["wi"]
        h=comp["he"]

        x=cx-w/2
        y=cy-h/2

        if comp["type"]=="Resistor":

            ET.SubElement(
                svg,
                "rect",
                x=str(x),
                y=str(y),
                width=str(w),
                height=str(h),
                rx="2",
                attrib={"class":"resistor"}
            )

            p1=(x,cy)
            p2=(x+w,cy)

        elif comp["type"]=="Battery":

            ET.SubElement(
                svg,
                "rect",
                x=str(x),
                y=str(y),
                width=str(w),
                height=str(h),
                rx="2",
                attrib={"class":"battery"}
            )

            p1=(cx,y)
            p2=(cx,y+h)

        elif comp["type"]=="LED":

            ET.SubElement(
                svg,
                "ellipse",
                cx=str(cx),
                cy=str(cy),
                rx="6",
                ry="12",
                attrib={"class":"led"}
            )

            p1 = (cx, y)   # Top pin
            p2 = (cx, y + h)   # Bottom pin

        elif comp["type"] == "Capacitor":

            ET.SubElement(
                svg,
                "rect",
                x=str(x),
                y=str(y),
                width=str(w),
                height=str(h),
                rx="2",
                attrib={"class": "capacitor"}
            )

            p1 = (cx, y)  # Top pin
            p2 = (cx, y + h)  # Bottom pin




        draw_pad(svg,* p1)
        draw_pad(svg,* p2)

        #

        ET.SubElement(
            svg,
            "text",
            x=str(cx),
            y=str(y-5),
            attrib={"class":"label"}
        ).text=comp["id"]

        ET.SubElement(
            svg,
            "text",
            x=str(p1[0] - 8),
            y=str(p1[1] - 3),
            attrib={"class": "label"}
        ).text = "1"

        ET.SubElement(
            svg,
            "text",
            x=str(p2[0] + 8),
            y=str(p2[1] - 3),
            attrib={"class": "label"}
        ).text = "2"

        comp_lookup[comp["id"]]={
            "pins":{1:p1,2:p2}
        }


    for net in data["nets"]:

        ax,ay=comp_lookup[net["from"]]["pins"][net["from_pin"]]
        cx,cy=comp_lookup[net["to"]]["pins"][net["to_pin"]]

        mx=(ax+cx)/2

        path=f"M {ax} {ay} L {mx} {ay} L {mx} {cy} L {cx} {cy}"

        ET.SubElement(
            svg,
            "path",
            d=path,
            attrib={"class":"trace"}
        )

    return ET.tostring(svg,encoding="unicode")


svg=create_pcb_2d_svg(pcb_data)

with open("pcb_layout_2d.svg","w") as f:
    f.write(svg)

print("PCB layout generated successfully.")
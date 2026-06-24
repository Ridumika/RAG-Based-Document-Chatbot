"""Generate the sample PDF used in the RAG demo. Run: python scripts/generate_sample_pdf.py"""

from pathlib import Path

from fpdf import FPDF

OUT = Path(__file__).resolve().parent.parent / "data" / "sample_docs" / "nexora_handbook.pdf"

# Each entry: (section title, list of paragraphs)
CHAPTERS = [
    (
        "Chapter 1 - Origins of Nexora Technologies",
        [
            "Nexora Technologies was founded in 2187 on the planet Velthara, a temperate "
            "world orbiting the binary stars Keth and Varin. The company began as a small "
            "navigation lab inside a converted hydroponics warehouse in Lumina City. Its "
            "first employees numbered only eleven, most of them graduate students who had "
            "grown tired of academic bureaucracy and wanted to build instruments that could "
            "actually fly aboard working starships.",

            "The founding team was led by Dr. Elira Kvant, a physicist who had previously "
            "studied quantum tunnelling at the Lumina Institute. She believed that "
            "conventional star charts were obsolete the moment they were printed, because "
            "Velthara's magnetic storms and rogue micro-singularities shifted local space "
            "geometry every few weeks. Nexora's early pitch was simple: build computers that "
            "could recalculate a safe route faster than a human navigator could panic.",

            "Within three years, Nexora secured its first major contract with the Veltharan "
            "Merchant Consortium. The deal required the company to install prototype guidance "
            "cores aboard twelve cargo haulers travelling between Velthara and Port Helix, "
            "its largest moon. The prototypes failed twice, melted once, and on the fourth "
            "attempt successfully predicted a solar flare that would have destroyed two "
            "ships. That single success turned Nexora from a laboratory curiosity into a "
            "company that bankers were willing to fund.",

            "By 2191, Nexora had grown to four hundred employees and opened a second campus "
            "at Aether Dock, an orbital station above Velthara's equator. The station "
            "allowed engineers to test navigation hardware in low gravity without launching "
            "full missions. It also gave Nexora a prestigious address, which mattered when "
            "competing against older firms like Orbis Corp that dominated the civilian "
            "transport market with cheaper, less ambitious products.",
        ],
    ),
    (
        "Chapter 2 - PrismOS and the Quantum Memory Revolution",
        [
            "PrismOS is Nexora's flagship product: a quantum memory operating system that "
            "stores navigational data inside a synthetic crystal lattice. The lattice is "
            "grown in vacuum chambers and doped with trace elements from the Kethar Expanse, "
            "a region of space known for unstable wormhole activity. When properly tuned, a "
            "PrismOS crystal no larger than a coffee mug can hold twelve petabytes of "
            "structured route data, sensor logs, and predictive models.",

            "Version 1.0 of PrismOS was unreliable and required cooling systems that "
            "occupied an entire cargo bay. Version 2.0 reduced the cooling footprint by "
            "seventy percent after Commander Jax Merid, Nexora's future CTO, joined the "
            "company and insisted that no captain would install a product that his engineers "
            "could not repair mid-flight with standard tools. Merid had commanded the "
            "starship Silver Meridian for eleven years and brought a practical discipline "
            "that balanced Dr. Kvant's theoretical ambitions.",

            "PrismOS 3.2, released in March 2194, introduced adaptive rerouting: the system "
            "could compare live sensor input against stored probability maps and suggest "
            "course corrections within milliseconds. Fleet reviews praised the release, "
            "though independent auditors noted that PrismOS still struggled when two wormhole "
            "anomalies overlapped in the same sector. Nexora acknowledged the limitation "
            "publicly and assigned a team led by Professor Mira Solenne to study the "
            "problem under the internal codename Project Starling.",

            "The economic impact of PrismOS was significant. Nexora reported revenue of "
            "1.8 billion credits in 2194, with sixty-two percent coming from PrismOS licences "
            "and maintenance contracts. Orbis Corp responded by discounting its drone "
            "navigation packages, but could not match Nexora's accuracy in high-risk regions. "
            "Analysts on Velthara began referring to the rivalry as the Lumina Duel, a "
            "marketing phrase Nexora's communications team pretended to dislike while "
            "quietly printing it on conference banners.",
        ],
    ),
    (
        "Chapter 3 - Project Starling and Deep-Space Research",
        [
            "Project Starling is Nexora's most secretive research initiative. Its stated goal "
            "is to map uncharted wormholes in the Kethar Expanse before rival governments "
            "or corporate scouts claim the routes. The project operates from a remote "
            "facility on Velthara's southern ice shelf, where electromagnetic interference "
            "from the planet's auroras is lowest. Only forty-three staff members hold full "
            "clearance, and even senior executives receive summaries rather than raw data.",

            "Professor Mira Solenne directs Project Starling. She joined Nexora after "
            "publishing a controversial paper arguing that wormholes could be ranked by "
            "stability scores derived from gravitational harmonics. Her team uses modified "
            "PrismOS arrays mounted on unmanned probes called Lark drones. Each Lark can "
            "survive for nine days in the Expanse before its shielding degrades. So far, "
            "seventeen Larks have been launched; nine returned usable data, five were lost "
            "to spatial shear, and three are still transmitting faint signals from unknown "
            "coordinates.",

            "The project's breakthrough came in late 2194 when Lark-11 detected a stable "
            " corridor between Velthara and a previously unmapped system codenamed Haven "
            "Theta. If the corridor holds, travel time to Haven Theta could drop from "
            "fourteen months to eleven days. Nexora has not announced the discovery, fearing "
            "that Orbis Corp or the Veltharan Space Guild would demand shared access before "
            "Nexora completes safety surveys. Dr. Kvant has told investors only that "
            "Starling is ahead of internal milestones.",

            "Ethics reviewers have raised questions about Nexora's obligation to report "
            "dangerous wormhole collapses to civilian pilots. Professor Solenne argued that "
            "premature disclosure could cause panic and reckless exploration. Nexora's "
            "legal department drafted a policy stating that confirmed lethal routes would be "
            "published within seventy-two hours, while uncertain readings would remain "
            "internal until verified. The policy satisfied regulators but left journalists "
            "skeptical, especially after a freelance pilot disappeared near the Expanse "
            "border in January 2195.",
        ],
    ),
    (
        "Chapter 4 - People, Places, and the Road Ahead",
        [
            "Nexora employs 4,200 people across Velthara and its colonies. Thirty-eight "
            "percent work in Research and Development, twenty-seven percent in manufacturing "
            "and quality control, and the remainder in sales, support, and administration. "
            "The company prides itself on hiring from Lumina City's universities, though "
            "critics say Nexora's internship program is so competitive that it drains talent "
            "from public research labs that cannot match its salaries.",

            "Lumina City remains Nexora's headquarters. The campus includes a public museum "
            "wing showcasing early navigation instruments and a simulated bridge where "
            "visitors can attempt to plot a course through a fictional storm. Port Helix, "
            "on Velthara's moon of the same name, hosts Nexora's largest manufacturing "
            "plant. Aether Dock handles orbital testing and executive transport. Together "
            "these three sites form what employees call the Triangle of Motion: ideas in "
            "Lumina, hardware in Port Helix, and proof in orbit.",

            "Orbis Corp remains Nexora's primary competitor. Orbis focuses on civilian "
            "transport drones and controls roughly sixty-one percent of the Veltharan cargo "
            "market. Orbis products are cheaper and easier to maintain, but they lack "
            "PrismOS-level precision. In 2193, Nexora signed a nine-hundred-million-credit "
            "contract with the Veltharan Space Guild to supply PrismOS units for the Fleet "
            "Navigator program, a deal that Orbis protested as unfair preferential treatment. "
            "The Guild denied the claim and noted that Orbis had failed three consecutive "
            "safety audits.",

            "Looking forward, Nexora plans to release PrismOS 4.0 with integrated Starling "
            "maps for licensed clients, expand its workforce to five thousand by 2197, and "
            "open a diplomatic office on Haven Theta if the wormhole corridor is confirmed. "
            "Dr. Kvant told shareholders that the company's mission remains unchanged: make "
            "deep space navigable for crews who cannot afford to guess. Commander Merid, "
            "more blunt as always, added that the goal is to ensure no captain ever again "
            "has to explain to a crew why the star chart was wrong.",
        ],
    ),
]


def write_paragraph(pdf: FPDF, text: str) -> None:
    pdf.set_font("Helvetica", size=11)
    pdf.multi_cell(0, 6, text)
    pdf.ln(4)


def main():
    OUT.parent.mkdir(parents=True, exist_ok=True)
    pdf = FPDF()
    pdf.set_auto_page_break(auto=True, margin=20)
    pdf.set_margins(20, 20, 20)

    pdf.add_page()
    pdf.set_font("Helvetica", "B", size=18)
    pdf.cell(0, 12, "Nexora Technologies Handbook", new_x="LMARGIN", new_y="NEXT")
    pdf.set_font("Helvetica", size=11)
    pdf.multi_cell(
        0,
        6,
        "A fictional reference document for the RAG student demo. "
        "All companies, people, and places in this handbook are imaginary.",
    )
    pdf.ln(6)

    for chapter_title, paragraphs in CHAPTERS:
        pdf.set_font("Helvetica", "B", size=13)
        pdf.cell(0, 10, chapter_title, new_x="LMARGIN", new_y="NEXT")
        pdf.ln(2)
        for para in paragraphs:
            write_paragraph(pdf, para)

    pdf.output(str(OUT))
    page_count = pdf.page_no()
    print(f"Wrote {OUT} ({page_count} pages, {OUT.stat().st_size} bytes)")


if __name__ == "__main__":
    main()

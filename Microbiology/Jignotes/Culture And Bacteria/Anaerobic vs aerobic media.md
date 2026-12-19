---
status: pending
tags: []
subject: Microbiology
topic: Culture And Bacteria
up: 54
---

# Anaerobic vs aerobic media

### Aerobic Media

Aerobic media are designated to support the growth and multiplication of obligate aerobes and facultative anaerobes. These microorganisms require molecular oxygen to survive or can tolerate its presence while utilizing it for energy production.

**Key Features of Aerobic Media**
*   **Oxygen Availability:** Cultivated in standard bacteriological incubators with normal atmospheric oxygen levels (~21% $O_2$).
*   **Composition:** Do not contain special oxygen-scavenging or reducing chemicals. They are formulated with basic nutrients like peptone, meat extract, yeast extract, and water.
*   **Redox Potential (Eh):** Maintains a highly positive redox potential suitable for aerobic respiration.

**Common Examples & Uses**
*   **Basal Media:** e.g., Nutrient agar, Peptone water. Used for non-fastidious organisms like *Staphylococcus* and *[[Escherichia coli]]*.
*   **Enriched Media:** e.g., Blood agar, Chocolate agar. Supplemented with blood or serum for fastidious organisms like *Streptococcus pneumoniae* and *[[Neisseria meningitidis]]*.
*   **Selective Media:** e.g., MacConkey agar, Deoxycholate citrate agar (DCA). Used to isolate specific aerobic/facultative organisms from mixed flora (e.g., intestinal pathogens).

---

### Anaerobic Media

Anaerobic media are specialized culture formulations designed to support the growth of obligate anaerobes. These bacteria lack the enzymes (like [[catalase]] and [[superoxide dismutase]]) needed to neutralize toxic reactive oxygen species, making oxygen lethal to them.

**Key Features of Anaerobic Media**
*   **Oxygen Depletion:** Cultivation requires an environment completely devoid of oxygen. 
*   **Reducing Agents:** These media are specifically formulated with chemical reducing agents that absorb oxygen and lower the redox potential (Eh) to a negative value, creating an ideal environment for anaerobiosis.
*   **Key Reducing Substances:**
    *   Sodium thioglycollate
    *   Ascorbic acid (Vitamin C)
    *   [[Glutathione]]
    *   [[Cysteine]]
    *   [[Glucose]]
    *   [[Unsaturated fatty acids]] (found in meat)
    *   Metallic iron

**Mnemonic to remember reducing agents:** 
**"MAC TV"**
*   **M**eat particles / **M**etallic iron
*   **A**scorbic acid
*   **C**ysteine
*   **T**hioglycollate
*   **V**itamin C (alternate name for Ascorbic acid) / **G**lutathione (replace V with G in your mind for **G**lutathione)

**Common Examples & Uses**
*   **Robertson's cooked meat broth (RCM):** The most widely used anaerobic liquid medium. Contains minced ox heart (beef heart) which provides glutathione and unsaturated fatty acids to absorb oxygen.
    *   *Saccharolytic anaerobes* (e.g., *[[Clostridium perfringens]]*) turn the meat pink/red.
    *   *Proteolytic anaerobes* (e.g., *[[Clostridium tetani]]*) digest the meat, turning it black with a foul, putrid odor.
*   **Thioglycollate broth:** A semi-solid liquid medium containing sodium thioglycollate which reduces oxygen to water. Strict anaerobes grow at the bottom, while aerobes grow at the top.
*   **Pre-Reduced Anaerobically Sterilized media (PRAS):** Enzyme-based media prepared, sterilized, and stored under oxygen-free conditions.
*   **Bacteroides bile esculin agar (BBE):** Selective medium for isolating *Bacteroides fragilis*.
*   **Neomycin blood agar:** Used to selectively isolate anaerobic bacteria from mixed clinical specimens.
*   **Egg yolk agar:** Used to detect lecithinase and [[lipase]] activity in *Clostridium* species (e.g., Nagler's reaction).

> [!warning] Diagram Alert
> Test tubes showing Thioglycollate broth with aerobic growth at the top and anaerobic growth at the bottom, alongside Robertson's cooked meat (RCM) broth showing red/pink meat for saccharolytic anaerobes and black meat for proteolytic anaerobes

---

### Comparative Analysis: Aerobic Media vs. Anaerobic Media

| Feature | Aerobic Media | Anaerobic Media |
| :--- | :--- | :--- |
| **Target Organisms** | Obligate aerobes, Facultative anaerobes, Microaerophiles | Obligate anaerobes, Aerotolerant anaerobes |
| **Oxygen Requirement** | Requires standard atmospheric oxygen (~21%) or enhanced $CO_2$ | Strictly requires the absence of molecular oxygen |
| **Redox Potential (Eh)** | Positive (+ve) | Highly Negative (-ve) |
| **Reducing Agents** | Absent | Present (e.g., Thioglycollate, Cysteine, Glutathione) |
| **Incubation Environment** | Standard bacteriological incubator | Anaerobic jar (e.g., McIntosh Filde's jar), Gas-pak system, or Anaerobic glove box |
| **Classic Examples** | Nutrient agar, Blood agar, MacConkey agar | Robertson's cooked meat broth, Thioglycollate broth, PRAS media |
| **Clinical Utilities** | Isolation of *[[Mycobacterium tuberculosis]]*, *[[Vibrio cholerae]]*, *Escherichia coli* | Isolation of *Clostridium tetani*, *Clostridium perfringens*, *Bacteroides fragilis* |

---

```dataviewjs
const current = dv.current();

// 1. TEMPLATE PROTECTION
if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);

    // 2. CHECK FOR VALID NUMBER
    if (!isNaN(upValue)) {
        
        // 3. GET SUBJECT FOLDER
        const subjectFolder = current.file.folder.split("/")[0];

        // 4. FETCH AND SORT NOTES
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        // 5. FIND NEIGHBORS
        const currentIndex = series.findIndex(p => p.file.path === current.file.path);

        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        // 6. RENDER CLICKABLE LINKS (Pure Markdown)
        let nav = "---\n**";
        
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }

        // Add spacing and a divider between the links
        nav += "** &emsp; | &emsp; **";

        if (nextPage) {
            nav += `[[${nextPage.file.path}|${nextPage.up}. ${nextPage.file.name}]] →`;
        } else {
            nav += `End of Subject ⏺`;
        }

        nav += "**";
        dv.paragraph(nav);

    } else {
        dv.paragraph("ℹ️ *Enter a decimal or integer in the 'up' property to enable navigation.*");
    }
}
```
---

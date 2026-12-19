---
status: pending
tags: []
subject: Pharmacology
topic: Antiseptics, Disinfectants And Ectoparasiticides
up: 1360
---

# Cetrimide

*(Note: While the provided texts strictly emphasize cetrimide's role in managing animal bite wounds for rabies prevention, fundamental details regarding its chemical classification as a quaternary ammonium compound are supplemented from general pharmacological knowledge and should be independently verified.)*

**Cetrimide** is a topical agent belonging to the class of Antiseptics and Disinfectants. It functions primarily as a cationic surfactant with potent cleansing and bactericidal properties.

#### Mechanism of Action
*   **Surface-Active Properties:** As a detergent, it alters the surface tension of liquids.
*   **Cellular Disruption:** It exerts a detergent-like action that increases the permeability of the bacterial membrane, leading to the leakage of vital intracellular constituents and subsequent bacterial cell death.
*   *Interaction Warning:* Because of its cationic nature, its germicidal activity can be severely diminished or neutralized by organic matter and anionic compounds, such as standard soaps (general pharmacological principle).

#### Clinical Application: Animal Bite Wounds and [[Rabies]] Prophylaxis
The most critical therapeutic protocol involving cetrimide is its use in the local treatment of animal bite wounds to prevent rabies. Prompt and aggressive local wound care is essential to mechanically remove and chemically inactivate the [[rabies virus]].

**Standard Protocol for Bite Wound Management:**
1.  **Mechanical Flushing:** The wound must be washed thoroughly with soap under running water for *at least 5 minutes*.
2.  **Chemical Disinfection:** Following the soap wash (and thorough rinsing to prevent neutralizing the cationic antiseptic), an appropriate antiseptic must be applied. The recommended agents are:
    *   **Cetrimide**
    *   Povidone iodine
    *   Alcohol
3.  **Local Infiltration:** For severe (Category III) bites, rabies immune globulin (RIG) must be infiltrated directly into the depth and around the margins of the wound to neutralize the virus locally.
4.  **Procedural Contraindications:** 
    *   Cauterization of the wound using [[carbolic acid]] is strictly contraindicated.
    *   Suturing of the bite wound must be avoided for at least 2 days to prevent sealing the virus inside the tissues.

**Mnemonic for Animal Bite Local Treatment: WASH**
*   **W**ater and soap wash (minimum 5 minutes).
*   **A**ntiseptics applied next (Cetrimide, Povidone iodine, or Alcohol).
*   **S**uturing is delayed (avoid for at least 2 days).
*   **H**yperimmune globulin (rabies immune globulin) infiltrated locally for Category III bites.

#### Comparison of Topical Antiseptics Used in Bite Wounds

| Antiseptic Agent | Characteristics & Usage Guidelines |
| :--- | :--- |
| **Cetrimide** | A cationic surfactant that inactivates pathogens through membrane disruption. Applied after thorough washing and rinsing of the bite wound. |
| **Povidone iodine** | A water-soluble complex that releases free [[iodine]] slowly. Non-irritating and non-staining with prolonged germicidal action. Also used for surgical scrubbing and [[burns]]. |
| **Alcohol** | Acts rapidly to denature bacterial proteins. Effective for immediate application on bite wounds following a thorough wash. |

> [!warning] Diagram Alert
> Flowchart detailing the stepwise local management of an animal bite wound, starting with a 5-minute soap wash, followed by the application of cetrimide/povidone-iodine, delayed suturing, and the local infiltration of RIG

---

```dataviewjs
const current = dv.current();

if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);
    if (!isNaN(upValue)) {
        const subjectFolder = current.file.folder.split("/")[0];
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        const currentIndex = series.findIndex(p => p.file.path === current.file.path);
        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        let nav = "---\n**";
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }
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

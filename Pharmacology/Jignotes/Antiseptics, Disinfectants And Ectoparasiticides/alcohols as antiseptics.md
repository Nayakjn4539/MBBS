---
status: pending
tags: []
subject: Pharmacology
topic: Antiseptics, Disinfectants And Ectoparasiticides
up: 1362
---

### Alcohols as Antiseptics

Ethyl alcohol (ethanol) and isopropyl alcohol are among the most widely used agents in the class of antiseptics and disinfectants. They are primarily used for their fast-acting, broad-spectrum antimicrobial activity on intact skin.

> [!warning] Diagram Alert
> Line graph showing the bell-shaped relationship between alcohol concentration (X-axis, 0-100%) and bactericidal efficacy (Y-axis), peaking at 70-90% and sharply dropping at 100%

#### Mechanism of Action
*   **Surface Action:** Applied to the skin surface, alcohol acts as an astringent, meaning it precipitates surface proteins and hardens the skin.
*   **Antimicrobial Action:** The primary mechanism by which alcohol kills microbes is through the **denaturation and precipitation of bacterial proteins**.
*   **Role of Water:** The presence of water is crucial for the penetration of the bacterial cell and subsequent protein denaturation. Therefore, pure/absolute alcohol is less effective than aqueous solutions. The mechanism is *not* due to simple dehydration of the bacterial protoplasm.

#### Concentration vs. Efficacy Profile
The efficacy of ethyl alcohol depends heavily on its concentration. 

| Alcohol Concentration | Antiseptic Efficacy | Reason/Notes |
| :--- | :--- | :--- |
| **< 20%** | Poor | Too dilute to effectively precipitate proteins. |
| **20% to 70%** | Increasing | Efficacy rises proportionally with concentration. |
| **70% to 90%** | **Maximum / Constant** | Optimal water-to-alcohol ratio for optimal penetration and protein denaturation. **70% ethyl alcohol** is the standard clinical preparation. |
| **> 90% to 100%** | Decreasing | 100% [[Alcohol - Acute and Chronic\|ethanol]] is highly dehydrating but a **poorer antiseptic**. Without water, proteins do not denature easily, and rapid dehydration merely preserves the bacteria without killing them. |

#### Clinical Uses
*   **Skin Antisepsis:** Used routinely as a 70% solution to wipe the skin prior to injections, venipuncture, and minor [[Tympanic Membrane#Surgical Procedures|surgical procedures]].
*   **Hand Sanitization:** Widely used in alcohol-based hand rubs for rapid degerming of hands in clinical settings. 

#### Limitations and Contraindications
*   **Lack of Sporicidal Activity:** Alcohol **does not kill [[Spores#Bacterial Spores|bacterial spores]]** (e.g., *Clostridium* or *Bacillus* species).
*   **Tissue Irritation:** It is highly irritant to sensitive tissues. It should **not** be applied to:
    *   Open wounds (causes severe pain and tissue damage/coagulum that can trap bacteria).
    *   Mucous membranes.
    *   Ulcers.
    *   The scrotum or other delicate skin areas.
*   **Instrument Disinfection:** Alcohol is generally **not useful for disinfecting [[Enucleation#Surgical Instruments|surgical instruments]]** because it promotes rusting of metal and lacks sporicidal properties.

#### Mnemonic: Classification of Antiseptics & Disinfectants
To remember where Alcohols fit into the broad classification of antiseptics, use the mnemonic **PHARMA GOD**:
*   **P** - Phenols (e.g., carbolic acid, hexachlorophene)
*   **H** - [[Halogens]] (e.g., iodine, chlorine)
*   **A** - **Alcohols (e.g., ethanol, isopropanol)**
*   **R** - su**R**face active agents (e.g., cetrimide)
*   **M** - Metallic salts (e.g., silver, zinc)
*   **A** - Acids (e.g., boric acid, acetic acid)
*   **G** - Gases (e.g., ethylene oxide, formaldehyde)
*   **O** - [[Oxidizing agents]] (e.g., hydrogen peroxide, potassium permanganate)
*   **D** - Dyes (e.g., gentian violet, acriflavine)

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

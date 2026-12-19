---
status: pending
tags: []
subject: Physiology
topic: Thymus, Lymphoid Tissues And Lymph
up: 458
---

# Lymph

### Formation and Characteristics of Lymph

Lymph is essentially a modified tissue fluid that is formed by transcapillary exchange and the movement of interstitial fluid into the lymphatic ducts. 

*   **Flow Rate:** The flow of lymph is much slower than blood, averaging about 1 mL/min in the thoracic duct.
*   **Osmotic Pressure:** Its colloidal osmotic pressure is generally lower than that of [[Blood|blood plasma]].
*   **Chyle:** Lymph draining from the intestinal lacteals has a high lipid content, giving it a characteristic milky-white appearance. This lipid-rich lymph is specifically referred to as chyle.
*   **Lymphagogues:** Substances or agents that increase the flow of lymph (often by increasing capillary permeability) are called lymphagogues.
*   **Unidirectional Flow:** The [[Mechanisms maintining Fluidity of Blood|endothelial cells]] of the terminal lymphatic capillaries overlap to form minute flap valves. These valves allow large particles and [[Chemical acid-base buffer systems\|interstitial fluid]] to enter easily but close to prevent any backflow, ensuring a one-way transport system.

> [!warning] Diagram Alert
> flowchart showing the formation of lymph from tissue fluid and its circulation through lymphatic vessels and nodes back into the venous system

### Composition of Lymph

The composition of lymph is similar to blood plasma but varies depending on the tissue it drains. 

| Constituent | Characteristics & Normal Values |
| :--- | :--- |
| **Water** | Major component, acts as the fluid solvent. |
| **Proteins** | 2-6 mg% (Concentration is much higher in lymph draining from the liver). |
| **Lipids** | High concentrations present, especially in the lymph draining from the intestine. |
| **Carbohydrates** | Concentration is lower compared to blood plasma. |
| **Clotting Factors** | Present; lymph draining from the liver is especially rich in [[clotting factors]]. |
| **Cells** | Primarily composed of [[lymphocytes]] and a small number of [[monocytes]]. |
| **Ions / Electrolytes** | Contains [[sodium]], [[potassium]], [[calcium]], chloride, sulfates, and [[phosphate]]. |

### Functions of Lymph and the Lymphatic System

The functions of lymph are critical for maintaining fluid balance, nutritional transport, and immune defense. 

**Mnemonic to remember the functions of Lymph:** **FLIP**
*   **F**luid return
*   **L**ipid transport
*   **I**mmunity
*   **P**rotein return

**1. Return of Tissue Fluid (Fluid Return)**
Lymphatic vessels continuously gather excess interstitial fluid from tissue spaces and return it to the systemic circulation, maintaining the body's overall fluid volume and preventing tissue edema.

**2. Transport of Dietary Lipids (Lipid Transport)**
Long-chain fatty acids, [[cholesterol]], and [[Vitamins (Fat Soluble - A, D, E, K)|fat-soluble vitamins]] absorbed from the gastrointestinal tract are packaged and transported via the intestinal lacteals (specialized lymphatic vessels) into the lymph before being delivered to the blood circulation.

**3. Defense and Phagocytosis (Immunity)**
As lymph flows through [[lymph nodes]], it acts as a highly effective filtration system. Mononuclear phagocytes and [[macrophages]] residing in the lymph nodes remove and destroy bacteria, pathogenic organisms, and foreign debris present in the lymph. 

**4. Return of High-Molecular-Weight Proteins (Protein Return)**
Appreciable quantities of [[plasma proteins]] routinely leak from blood capillaries into the interstitial fluid. Because these macromolecules are too large to re-enter the venous capillaries, they are picked up by the highly permeable lymphatic capillaries. Approximately 25-50% of the total circulating plasma proteins are returned to the blood via lymph every single day.

### Clinical and Applied Physiology

**Avascular / Alymphatic Tissues**
Not all tissues in the human body possess a lymphatic drainage system. 

**Mnemonic to remember structures without lymphatics:** **B**lood **C**annot **T**ravel **P**ast **C**NS
*   **B**one
*   **C**artilage
*   **T**eeth
*   **P**lacenta
*   **C**NS ([[Central Nervous System]])

**Lymphedema**
A failure in the lymphatic drainage system leads to the accumulation of protein-rich fluid in the tissue spaces, a condition known as [[lymphedema]]. Common causes include:
*   **Surgical removal:** e.g., removal of axillary lymph nodes during a radical mastectomy.
*   **Infections:** e.g., parasitic occlusion of lymphatic vessels as seen in filariasis.
*   **Inflammation:** e.g., lymphangitis.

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

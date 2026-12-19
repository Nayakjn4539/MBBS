---
status: pending
tags: []
subject: Physiology
topic: Intestinal Secretion
up: 656
---

# Crypts of Lieberkühn

### Crypts of Lieberkühn (Intestinal Glands)

**Definition and Location**
*   The **Crypts of Lieberkühn** are small, deep, tubular glands or pits located at the base of the **intestinal villi**.
*   They are distributed throughout the entire mucosal surface of both the **small intestine** and the **large intestine** (colon).
*   These glandular structures are named after the German physician Johann Nathanael Lieberkühn, who first described them in detail.

> [!warning] Diagram Alert
> Histological structure of the intestinal mucosa showing villi and the Crypts of Lieberkühn at their base, including the arrangement of various cell types

### Cellular Composition of the Crypts
The epithelium covering the surfaces of the crypts is composed of a variety of specialized cell types that play distinct roles in secretion, defense, and mucosal renewal:

| Cell Type | Location within Crypt | Primary Function |
| :--- | :--- | :--- |
| **Enterocytes** (Epithelial cells) | Lining the crypt walls | Secrete large quantities of water and electrolytes (isotonic fluid) into the lumen. |
| **[[Goblet cells]]** | Interspersed among enterocytes | Secrete **mucus** that lubricates intestinal contents and protects the mucosal surfaces. |
| **Paneth cells** | Base of the crypts | Secrete **antimicrobial peptides** (such as defensins and lysozymes) and store zinc to provide local host defense. |
| **Stem cells** | Base and lower regions | Undergo continuous division to provide for the continual turnover of the crypt and villus epithelium; the entire epithelium turns over every 3–5 days. |
| **Enteroendocrine cells** | Scattered throughout | Secrete various **gastrointestinal hormones** (includes Kulchitsky cells, Enterochromaffin cells, and Argentaffin cells). |

*Mnemonic to remember the major cells of the Crypts of Lieberkühn:* **PEGS**
*   **P** = **Paneth cells**
*   **E** = **Enterocytes** (and Enteroendocrine cells)
*   **G** = **Goblet cells**
*   **S** = **Stem cells**

### Functions in Intestinal Secretion

#### 1. Secretion in the Small Intestine
*   **Volume and Properties:** The crypts in the small intestine secrete approximately **1800 mL/day** of intestinal juice (succus entericus). The secretion is almost pure [[extracellular fluid]] and is slightly alkaline, with a pH ranging from **7.5 to 8.0**.
*   **Mechanism of Action:** The fluid secreted by the crypts flows outward into the intestinal lumen and is rapidly reabsorbed by the enterocytes covering the adjacent **intestinal villi**.
*   **Physiological Role:** This continuous flow of fluid provides a watery vehicle that facilitates the mixing of **chyme** and aids in the rapid absorption of nutrients, water, and electrolytes back into the blood via the villi. 

#### 2. Secretion in the Large Intestine (Colon)
*   **Secretory Differences:** The mucous membrane of the large intestine also contains many Crypts of Lieberkühn, but structurally lacks villi entirely.
*   **Composition:** These crypts secrete an isotonic solution enriched with large amounts of **bicarbonate** ($HCO_3^-$) and **[[potassium]]** ($K^+$), alongside abundant mucus from the high density of goblet cells.
*   **Enzyme Activity:** Importantly, **no digestive enzymes** are secreted in the colonic crypts.
*   **Physiological Role:** The thick mucus protects the colonic mucosa from excoriation, binds the fecal matter together, and the bicarbonate neutralizes acids formed by the resident **bacterial flora**.

### Clinical Significance

*   **Secretory Diarrhea**: Pathogens can hijack the secretory mechanisms of the crypts. For example, the **cholera toxin** increases cyclic AMP in the crypt enterocytes, leading to a massive active secretion of chloride ($Cl^-$) and bicarbonate ($HCO_3^-$) into the lumen, followed by water. This overwhelms the absorptive capacity of the intestines, resulting in profuse, watery diarrhea.
*   **Radiation and Chemotherapy Susceptibility**: Because the **stem cells** located in the crypts divide rapidly to replace the intestinal lining every 3-5 days, they are highly susceptible to damage from radiation and anti-cancer drugs. This explains the severe gastrointestinal side effects (like nausea, mucosal ulceration, and diarrhea) common in cancer therapies.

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

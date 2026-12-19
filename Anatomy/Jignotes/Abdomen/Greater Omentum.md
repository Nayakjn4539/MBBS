---
status: pending
tags: []
subject: Anatomy
topic: Abdomen
up: 583
---

# Greater Omentum

### Gross Anatomy and Location
The greater omentum is a large, apron-like, fenestrated fold of [[peritoneum]] that hangs down from the greater curvature of the [[stomach]] and covers the loops of the small intestine to a varying extent. Due to its highly mobile nature and protective role, it is classically referred to as the **"abdominal policeman"**.

### Embryological Development
The greater omentum is derived entirely from the **dorsal mesogastrium**. As the stomach undergoes complex rotations during embryonic development, the dorsal mesogastrium elongates and bulges caudally, forming the characteristic multi-layered apron. 

### Structure and Folding (The Four Layers)
The greater omentum is a unique structure consisting of **four layers** of peritoneum that are fused together. 

1. **Descent:** The anterior two layers (Layers 1 and 2) descend from the greater curvature of the stomach and the proximal superior part of the duodenum into the peritoneal cavity.
2. **Folding:** They then fold sharply backwards upon themselves to form the posterior two layers (Layers 3 and 4), which ascend towards the posterior abdominal wall.
3. **Layer Reversal:** Due to this U-turn folding, **the first layer becomes the fourth layer**, and **the second layer becomes the third layer**.
4. **Fusion and Attachments:** 
   * In its upper part, the ascending fourth layer partially fuses with the anterior surface of the [[transverse colon]] and the transverse mesocolon.
   * The portion of the greater omentum situated above the transverse colon (connecting it directly to the stomach) is referred to as the **gastrocolic ligament**.
5. **Relationship to Lesser Sac:** The potential space between the descending second layer and the ascending third layer forms the lower recess of the [[lesser sac]] (omental bursa). In adults, this space usually becomes obliterated by fusion of the layers, except for a small 2.5 cm pocket just below the greater curvature of the stomach.

> [!warning] Diagram Alert
> sagittal section of the abdomen showing the four peritoneal layers of the greater omentum descending from the stomach, folding, and attaching to the transverse colon

### Contents of the Greater Omentum
| Structure | Description |
| :--- | :--- |
| **Vessels** | The **right and left gastroepiploic (gastro-omental) vessels** run and anastomose between the first two layers, just inferior to the greater curvature of the stomach. |
| **Adipose Tissue** | Contains highly variable quantities of fat; it acts as a primary storage depot for fat, which is particularly abundant in obese individuals. |
| **Milky Spots** | Microscopic collections of macrophages and lymphoid aggregates scattered throughout the tissue. These spots directly interface with the peritoneal cavity to facilitate fluid absorption and immune defense. |

### Functions
* **Infection Isolation ("Abdominal Policeman"):** The greater omentum is highly mobile. It migrates to sites of inflammation (e.g., an inflamed appendix or a perforated ulcer) and wraps around the infected organ, sealing it off to prevent the spread of infection (localized peritonitis instead of generalized peritonitis).
* **Immunological Surveillance:** The macrophages within the "milky spots" identify and eliminate intraperitoneal pathogens and tumor cells.
* **Energy Storage & Insulation:** It stores large amounts of fat, providing both thermal insulation for the abdominal viscera and a reserve of energy.

### Clinical Anatomy
* **Surgical Access to the Lesser Sac:** To access the pancreas and the lesser sac during abdominal surgery, surgeons can divide the greater omentum. This is typically done by cutting through the posterior layer of the greater omentum where it loosely attaches to the transverse colon, or by dividing it directly inferior to the gastroepiploic vessels along the greater curvature.
* **Internal Hernias:** In rare instances, naturally occurring fenestrations or defects in the greater omentum can trap loops of the intestine, leading to an internal hernia and potential bowel strangulation. 

### Mnemonic
To easily remember the characteristics and roles of the Greater Omentum, think of the **FAT COP**:
* **F**at storage depot
* **A**dhesions formed to wall off infections
* **T**ransverse colon attachment
* **C**ontains gastroepiploic vessels
* **O**mentum (derived from dorsal mesogastrium)
* **P**oliceman of the abdomen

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

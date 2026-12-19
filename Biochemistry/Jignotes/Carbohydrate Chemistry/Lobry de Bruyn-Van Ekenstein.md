---
status: pending
tags: []
subject: Biochemistry
topic: Carbohydrate Chemistry
up: 162
---

# Lobry de Bruyn-Van Ekenstein

### Lobry de Bruyn-Van Ekenstein Transformation

**Definition and Core Concept**
* The **[[Lobry de Bruyn-Van Ekenstein#Lobry de Bruyn-Van Ekenstein Transformation|Lobry de Bruyn-Van Ekenstein transformation]]** is a biochemical reaction describing the interconversion and isomerization of related [[monosaccharides]] when they are exposed to mild or dilute alkali solutions.
* While monosaccharides are generally stable in dilute acids, they are highly sensitive to alkalis, which triggers this specific structural rearrangement. 
* Examples of mild alkalis that can induce this reaction include barium hydroxide (Ba(OH)2) and calcium hydroxide (Ca(OH)2).

**Mechanism of Action: The Enediol Intermediate**
* Under mild alkaline conditions, [[carbohydrates]] that contain a free aldehyde group or a free keto group undergo a process called tautomerization.
* This tautomerization leads to the formation of a shared, highly reactive intermediate known as an **[[Common reactions of Monosaccharides|enediol]]**. 
* Structurally, an enediol features two hydroxyl groups attached directly to a double-bonded carbon atom.

**Classic Biochemical Example: The Equilibrium Mixture**
* The most prominent example of the Lobry de Bruyn-Van Ekenstein transformation involves the interconversion of three specific 6-carbon sugars (hexoses).
* When D-glucose is treated with a dilute alkali, it isomerizes to form an equilibrium mixture consisting of three distinct sugars:
  1. **D-glucose** (an aldose)
  2. **D-fructose** (a ketose)
  3. **D-mannose** (an aldose and the C-2 epimer of glucose).
* This interconversion is possible exclusively because all three of these sugars share the exact same enediol intermediate.

> [!warning] Diagram Alert
> flowchart showing the interconversion of d-glucose d-fructose and d-mannose via the common enediol intermediate in the presence of dilute alkali

**Biochemical and Clinical Significance**
* **Reducing Properties:** Because enediols are highly reactive, sugars that form them in alkaline solutions act as powerful reducing agents. 
* **Diagnostic Laboratory Tests:** This transformation forms the chemical basis for common clinical tests utilized to detect reducing sugars in the urine (such as Benedict's reaction). In the alkaline medium of Benedict's reagent, the sugars tautomerize into enediols, which powerfully reduce cupric ions (Cu++) to cuprous ions (Cu+) to produce a detectable color change.

### Sugars of the Classic Transformation

| Feature | D-glucose | D-fructose | D-mannose |
| :--- | :--- | :--- | :--- |
| **Functional Group** | Aldehyde group (Aldohexose) | Keto group (Ketohexose) | Aldehyde group (Aldohexose) |
| **Structural Relationship** | Reference sugar | Functional isomer of glucose | C-2 Epimer of glucose |
| **Alkaline Intermediate** | Common enediol | Common enediol | Common enediol |

**Mnemonic**
To easily remember the three major sugars that interconvert via the Lobry de Bruyn-Van Ekenstein transformation in an alkaline solution, use the phrase:
**"Good Friends Meet in Alkaline clubs"**
* **G**ood = **[[Glucose]]**
* **F**riends = **[[Fructose]]**
* **M**eet = **[[Mannose]]**
* **Alkaline** = Triggered by dilute **alkali**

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

---
status: pending
tags: []
subject: Pharmacology
topic: Drugs For Peptic Ulcer
up: 778
---

# Calcium Carbonate

### Classification
Calcium carbonate ($CaCO_3$) is a widely used, relatively inexpensive nonsystemic antacid. It is frequently utilized in the management of [[peptic ulcer disease]] to partially neutralize gastric acid and protect the stomach mucosa.

### Mechanism of Action
When administered orally, calcium carbonate directly interacts with the acidic environment of the stomach. 
* It chemically reacts with [[Nitric Acid and Hydrochloric Acid|hydrochloric acid]] ($HCl$) secreted by [[parietal cells]].
* This neutralization reaction yields carbon dioxide ($CO_2$) and calcium chloride ($CaCl_2$).
* By increasing the local gastric pH, it helps shield the vulnerable gastric mucosa from further acid-mediated injury.

> [!warning] Diagram Alert
> chemical reaction of calcium carbonate with gastric hydrochloric acid and its subsequent effects on stomach ph

### Dosage and Administration
* **Standard dose:** For its antacid properties, the typical oral dose is 1–2 g/day. 
* It is generally considered a well-tolerated preparation.

### Clinical Indications
While its primary context here is as an antacid for peptic ulcer disease, it serves multiple physiological functions:
* **Peptic Ulcer Disease / Acid Hypersecretion:** Provides symptomatic relief by buffering gastric acid.
* **[[Chronic Kidney Disease]] (CKD):** Prescribed to restrict phosphate absorption in the gastrointestinal tract (acting as a phosphate binder).
* **[[Inflammatory Bowel Disease]]:** Used to restrict oxalate absorption in the gut.

### Pharmacokinetics & Drug Interactions
* **Acid-Dependent Absorption:** The gastrointestinal absorption of calcium carbonate is highly dependent on an acidic gastric pH.
* **Interaction with Acid Suppressants:** Concomitant use of prolonged acid-suppressive therapies, such as proton-pump inhibitors (PPIs) or H2-histamine receptor blockers, elevates gastric pH and consequently impairs the absorption of calcium carbonate. 
* **Clinical Alternative:** If [[rickets#Calcium Supplementation|calcium supplementation]] is required for a patient on chronic acid suppressive therapy, calcium citrate is the preferred agent, as the absorption of the citrate salt remains unaffected by an elevated gastric pH.

### Mnemonic
To easily remember the key features of Calcium carbonate, use the mnemonic **CALCIUM**:

* **C** - **C**heap and well-tolerated
* **A** - **A**ntacid (Nonsystemic)
* **L** - **L**owers phosphate absorption in chronic kidney disease
* **C** - **C**onverts to $CO_2$ and $CaCl_2$ when mixed with $HCl$
* **I** - **I**mpaired absorption when given with proton-pump inhibitors
* **U** - **U**lcer protection via acid neutralization
* **M** - **M**aximize absorption by switching to calcium citrate if gastric pH is high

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

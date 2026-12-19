---
status: pending
tags: []
subject: Pharmacology
topic: Antiamoebic Drugs
up: 1195
---

# Emetine

### Basic Pharmacology of Emetine
* **Chemical Classification:** Emetine is an organic compound that is chemically classified as an alkaloid. 
* **Therapeutic Context:** It is a pharmacological agent traditionally utilized within the scope of Antiamoebic Drugs to treat [[amebiasis]] (amebic dysentery), an infection caused by the protozoan parasite [[Entamoeba histolytica]].

### Pharmacokinetics and Drug Toxicity
* **Rate of Elimination:** The physiological elimination of emetine from the body is notably slow. 
* **Cumulative Effect:** Because it is not rapidly cleared, repeated therapeutic administration of emetine results in cumulative drug accumulation within the body.
* **Clinical Consequence:** This direct accumulation is responsible for causing significant drug toxicity in patients, requiring careful clinical consideration. 

**Funny & Easy Mnemonic:**
To remember the major drugs explicitly noted for causing toxicity due to slow elimination and accumulation, remember that they **C-D-E**ccumulate!
* **C** - [[Chloroquine]]
* **D** - [[Digoxin]]
* **E** - Emetine

### Context: Classification of Antiamoebic Drugs
Due to the risk of developing invasive disease (such as an amebic liver abscess) and the danger of asymptomatic carriers spreading the infection, antiamoebic therapies are strictly categorized according to their primary site of action. 

| Class of Antiamoebic Drugs | Primary Site of Action | Clinical Examples |
| :--- | :--- | :--- |
| **Luminal amebicides** | Act directly on the parasite within the lumen of the bowel. | Iodoquinol, [[paromomycin]], and [[Dilozanide furoate#Diloxanide Furoate\|diloxanide furoate]]. |
| **Systemic amebicides** | Effective against amebas that have invaded the intestinal wall and the liver. | *(Note: While medical literature outside these sources classifies emetine here, specific examples are omitted in the provided text).* |
| **Mixed amebicides** | Highly effective against both the luminal and the systemic (tissue) forms of the disease. | [[Metronidazole]]. |

*(Note: If a mixed amebicide like metronidazole is used, luminal concentrations are often too low for single-drug eradication, frequently requiring the addition of a luminal amebicide like iodoquinol or paromomycin for a complete cure).*

> [!warning] Diagram Alert
> Flowchart detailing the life cycle of Entamoeba histolytica through the human body, indicating the exact physiological sites of action for luminal, systemic, and mixed amebicides.

*(Note: Detailed information regarding the exact mechanism of action, specific therapeutic dosages, and the exact clinical presentation of toxicity for Emetine is not present in the provided sources. Please independently verify those specific details for clinical practice).*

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

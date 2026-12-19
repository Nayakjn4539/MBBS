---
status: pending
tags: []
subject: Pharmacology
topic: Drugs For Constipation And Diarrhoea
up: 860
---

# Oral Rehydration

### Principles of Oral Rehydration
- The fundamental principle in the management of [[diarrhoea]] is the correction of fluid and electrolyte loss using [[Acute Diarrhoeal Diseases|Oral Rehydration Solution]].
- **Mechanism of Action**: ORS relies on intact transport mechanisms within the intestinal epithelium. The formulation contains [[glucose]], which is actively absorbed into intestinal cells, effectively drawing water and [[sodium]] along with it to rehydrate the patient. 

### Characteristics of an Ideal Oral Rehydration Solution
To ensure optimal fluid absorption and prevent the osmotic worsening of symptoms, an ideal ORS must meet specific biochemical criteria:
- **Osmolarity**: The fluid should be isotonic or somewhat hypotonic, with a total osmolarity between **200–310 mOsm/L**. This mimics the osmolarity of plasma, which is approximately 290 mOsm/L.
- **Glucose-Sodium Ratio**: The molar ratio of glucose should be equal to or slightly higher than the concentration of sodium to effectively drive the co-transporter. However, the glucose concentration must not exceed **110 mM** to avoid inducing osmotic diarrhoea.
- **Electrolyte Replenishment**: The solution must contain sufficient [[potassium]] (**15–25 mM**) and an alkalinizing base like bicarbonate or [[citrate]] (**8–12 mM**) to properly make up for the losses excreted in stool.

### [[World Health Organization#World Health Organization|World Health Organization]] Standard ORS Formula (1984)
The World Health Organization established a standard composition for ORS to provide a universal, safe, and effective treatment. 

*Mnemonic to remember the components of ORS*: **S**ome **P**atients **C**an **C**onsume **G**lucose (Sodium, Potassium, Chloride, Citrate, Glucose).

| Component | Concentration |
| :--- | :--- |
| **Sodium (Na+)** | 90 mM |
| **Potassium (K+)** | 20 mM |
| **Chloride (Cl-)** | 80 mM |
| **Citrate (Base)** | 10 mM |
| **Glucose** | 110 mM |
| **Total Osmolarity** | **310 mOsm/L** |

*Pharmacological Note on Formulation*: In the standardized formula, trisodium citrate was utilized in place of [[sodium bicarbonate]]. Powders containing bicarbonate often caked and developed a brown colour due to the formation of furfural compounds in the presence of glucose, which severely limited the shelf life of the packets. 

### Recent Advancements and Administration Guidelines
- **[[Low Osmolarity ORS]] and Zinc**: Current global health protocols strongly advocate for the use of low osmolarity oral rehydration salts combined with [[National Diarrhoeal Disease Control Programme#Zinc Supplementation|zinc supplementation]] to improve outcomes and decrease the duration of diarrheal diseases.
- **Dosing in Moderate Dehydration**: Patients presenting with moderate dehydration should be administered **100 ml/kg** of ORS over a period of **4 to 6 hours**. This should be given in multiple, small, divided doses to ensure optimal absorption and prevent vomiting. Maintenance dosing must be adjusted based on the severity of ongoing fluid losses.

> [!warning] Diagram Alert
> diagram of the intestinal epithelium demonstrating the sodium-glucose co-transport mechanism driving water absorption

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

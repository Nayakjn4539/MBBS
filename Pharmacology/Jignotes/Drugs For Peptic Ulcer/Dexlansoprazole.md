---
status: pending
tags: []
subject: Pharmacology
topic: Drugs For Peptic Ulcer
up: 768
---

# Dexlansoprazole

#### Chemistry and Classification
- **Dexlansoprazole** is the R-enantiomer of the drug **[[lansoprazole]]**.
- It is pharmacologically classified as a **Proton-Pump Inhibitor** (**[[Childhood Immunization Programme|PPI]]**) used to manage acid-peptic disorders.

#### Mechanism of Action
> [!warning] Diagram Alert
> mechanism of action of proton pump inhibitors on the gastric parietal cell
- It acts as a potent suppressor of **gastric acid secretion**.
- **Dexlansoprazole** targets and inhibits the **gastric H+,K+-ATPase** (commonly referred to as the **proton pump**) located in the gastric mucosa.
- By inhibiting this final step of acid secretion, it diminishes the daily production of both basal and stimulated **gastric acid** by 80% to 95%.

#### Route and Dosage
| Route of Administration | Daily Dosage |
| :--- | :--- |
| Oral | 30–60 mg/day |

#### Therapeutic Uses
Despite belonging to the broader category of anti-ulcer drugs, **dexlansoprazole** has specific clinical indications:
- **[[Gastro-oesophageal reflux Disease|Gastroesophageal reflux disease]]** (**GERD**).
- **Erosive esophagitis**.
- *Important Note:* **Dexlansoprazole** is currently *not* labeled for the treatment of active **[[peptic ulcers]]**.

#### Adverse Effects
While it is generally well tolerated by most patients, the following adverse reactions have been documented:
- **[[Acute Diarrhoeal Diseases|Diarrhea]]**.
- Increased risk of **[[osteoporosis]]**-related **bone fractures** (typically involving the hip, wrist, or spine).
- **[[Glomerulonephritis#Interstitial Nephritis|Interstitial nephritis]]**.
- **Cyanocobalamin deficiency** (**[[vitamin B12 deficiency]]**), which is particularly associated with daily, long-term use.

*Mnemonic to remember the adverse effects of Dexlansoprazole:* **DOC** is **I**ll
- **D**iarrhea
- **O**steoporosis-related fractures
- **C**yanocobalamin (Vit B12) deficiency
- **I**nterstitial nephritis

#### Drug Interactions
- **Dexlansoprazole** has a possible drug interaction with the antiplatelet agent **[[clopidogrel]]**, though the clinical significance of this interaction remains controversial.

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

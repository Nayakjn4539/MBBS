---
status: pending
tags: []
subject: Pharmacology
topic: Drugs For Peptic Ulcer
up: 770
---

# Misoprostol

### Classification and Chemistry
Misoprostol (15-deoxy-16-hydroxy-16-methyl-PGE1) is a synthetic analog of Prostaglandin E1 (PGE1). It serves as a potent mucosal protective agent and an inhibitor of gastric acid secretion. 

### Mechanism of Action
The pharmacological effects of misoprostol are primarily mediated by its interaction with specific [[prostaglandin receptors]] in different tissues:

*   **Gastrointestinal Tract:** 
    *   **Antisecretory Action:** Misoprostol binds directly to EPr3 receptors located on the [[parietal cells]] of the stomach. This interaction stimulates the inhibitory Gi pathway, causing a decrease in intracellular [[cyclic AMP]] (cAMP) levels, which consequently reduces both basal and stimulated gastric acid secretion. 
    *   **Cytoprotective Action:** It exerts a profound GI cytoprotective effect by stimulating the local production and secretion of mucus and bicarbonate. It also enhances mucosal blood flow, maintaining the integrity of the gastric mucosa against aggressive factors.
*   **Uterus & Cervix:** It interacts with prostaglandin receptors in the myometrium and cervix, inducing strong uterine contractions and promoting cervical ripening.

> [!warning] Diagram Alert
> A cellular flowchart illustrating Misoprostol binding to the EPr3 receptor on a gastric parietal cell, activating the Gi protein, inhibiting adenylyl cyclase, lowering cAMP, and ultimately blocking the H+/K+ ATPase proton pump, alongside its parallel effect on superficial epithelial cells to secrete mucus and bicarbonate.

### Clinical Indications & Dosage

| Clinical Indication | Dosage & Route | Key Notes |
| :--- | :--- | :--- |
| **Prevention of NSAID-induced gastric ulcers** | 200 µg orally, 4 times a day. | Co-administered with chronic [[NSAIDs\|nonsteroidal anti-inflammatory drugs]] (e.g., in [[Orthopaedics/Jignotes/Joint Disorders/Rheumatoid Arthritis]] patients). A combination product containing [[diclofenac]] and misoprostol is available. |
| **[[Duodenal ulcers]]** | Doses of 100 to 200 µg orally. | Accelerates the healing of duodenal ulcers. |
| **Medical abortion** | 400 µg orally (or vaginally). | Administered 48 hours after [[Corticosteroid Antagonists#Mifepristone\|mifepristone]] for the termination of early pregnancy. If mifepristone is unavailable, 800 µg vaginally or sublingually every 3-12 hours for three doses is used. |
| **Cervical ripening / Labor induction** (Off-label) | 100 µg orally OR 25 µg vaginally. | Highly effective and lower cost compared to other agents. Must be discontinued at least 3 hours before starting [[oxytocin]] therapy. |
| **[[Postpartum hemorrhage]] (PPH)** | Prevention: 600 µg orally. <br>Treatment: 800 µg sublingually. | Provides a rapid uterotonic effect to control bleeding. |

### Adverse Effects
The use of misoprostol is often limited by its side effect profile, which is predominantly gastrointestinal and gynecological in nature:
*   **Gastrointestinal:** [[Acute Diarrhoeal Diseases\|Diarrhea]] is very common and dose-dependent. Patients also frequently experience [[Chronic abdominal pain|abdominal pain]], abdominal cramps, and nausea.
*   **Gynecological/Obstetric:** When used for reproductive purposes, it causes vaginal bleeding and severe uterine cramps. 
*   **Severe Obstetric Complications:** Overdosage or hypersensitivity during labor induction can lead to dangerous uterine hyperstimulation and, rarely, [[uterine rupture]].

### Contraindications
*   **Pregnancy (when used for GI indications):** Misoprostol is strictly contraindicated for ulcer prophylaxis in pregnant women because of its strong potential to induce [[abortion]].

### Mnemonic
To quickly recall the key high-yield properties of **MISOPROSTOL**, remember the acronym **MISO**:
*   **M** - **M**ucosal protective agent (increases mucus and bicarbonate).
*   **I** - **I**nduces labor, abortion, and prevents postpartum hemorrhage.
*   **S** - **S**ecretion of acid is reduced (via EPr3 receptors and decreased cAMP).
*   **O** - **O**h my stomach! (Diarrhea and abdominal cramps are major dose-limiting side effects).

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

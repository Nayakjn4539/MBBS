---
status: pending
tags: []
subject: Pharmacology
topic: Antiemetic, Prokinetic And Biliary Drugs
up: 809
---

# 5-HT3 Antagonists as Antiemetic-Prokinetics

### 5-HT3 Receptor Antagonists

**[[5-HT3 Antagonists as Antiemetic-Prokinetics#5-HT3 Receptor Antagonists|5-HT3 receptor antagonists]]** are a class of highly potent and selective drugs primarily utilized for their antiemetic properties. Unlike other serotonin receptors which are G protein-coupled, the **[[5-HT receptors and signaling mechanisms#5-HT3 Receptor|5-HT3 receptor]]** is a **ligand-gated cation channel**. While they are classified under the broad category of gastrointestinal drugs, they are strictly antiemetics and do not possess significant prokinetic activity (prokinetic effects in the serotonin family are mediated by **5-HT4 receptors**).

#### Mechanism of Action
The antiemetic efficacy of these agents stems from their ability to block **[[serotonin]]** (5-HT) at multiple key levels involved in the emetic reflex:
1. **Peripheral Blockade:** Cytotoxic drugs, radiation, and surgical trauma trigger the release of massive amounts of serotonin from **enterochromaffin cells** in the **[[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]]**. The drugs block the local **5-HT3 receptors** on extrinsic primary afferent neurons (vagal and spinal afferents) of the **[[enteric nervous system]]**, preventing the transmission of nausea/vomiting signals to the brain.
2. **Central Blockade:** They block **5-HT3 receptors** located in the **chemoreceptor trigger zone** (CTZ) of the area postrema and the **nucleus tractus solitarius** (NTS) in the **medulla oblongata**.

> [!warning] Diagram Alert
> flowchart showing the release of serotonin from enterochromaffin cells stimulating vagal afferents leading to the chemoreceptor trigger zone and vomiting center in the brainstem

#### Key Drugs in the Class
The drugs in this class can be easily identified by the suffix **"-setron"**. 

| Drug | Clinical Pearls & Pharmacokinetics |
| :--- | :--- |
| **[[Ondansetron]]** | The prototype agent. Shortest acting. Considered the gold standard for **postoperative nausea and vomiting** (PONV). Available orally and parenterally. |
| **[[Palonosetron]]** | The longest-acting and most potent agent. Highly effective for *delayed* emesis. Often combined with **netupitant** (an **NK1 receptor antagonist**) and **[[dexamethasone]]**. |
| **[[Granisetron]]** | Available as a highly convenient **transdermal formulation** (patch) that is applied 24–48 hours before chemotherapy and can be worn for up to 7 days. |
| **Dolasetron** | Similar efficacy to ondansetron; administered intravenously or orally. |
| **[[Ramosetron]]** | A newer, highly potent agent in this class. |

#### Clinical Indications
**5-HT3 receptor antagonists** are the drugs of choice for specific, high-intensity emetogenic triggers. 

*   **Chemotherapy-induced nausea and vomiting (CINV):** Highly effective for the acute phase (within 24 hours of chemotherapy). Usually administered as a single IV dose infused over 15 minutes, starting 30 minutes before chemotherapy. 
*   **Postoperative nausea and vomiting (PONV):** Highly efficacious in both adults and children.
*   **Radiation-induced vomiting:** Specifically secondary to upper abdominal irradiation.
*   **[[Hyperemesis gravidarum]]:** Used effectively for severe morning sickness.

*Clinical limitation:* They are **ineffective** against **[[motion sickness]]** because motion-induced emesis relies on vestibular apparatus pathways mediated by histamine and acetylcholine, not serotonin.

#### Adverse Effects
These drugs are largely safe and remarkably well-tolerated, lacking the severe side effects seen with older antiemetics (like dopamine antagonists). 
*   **Common:** Mild **headache**, **dizziness**, and minor gastrointestinal disturbances (**[[Epidemiology & control of acute diarrheal disease|diarrhea]]** or **[[constipation]]**).
*   **Cardiac:** Can cause **QT prolongation** on an electrocardiogram. Caution is advised when prescribing them to patients with preexisting arrhythmias or those taking other QT-prolonging medications.
*   **Advantages over older drugs:** They do *not* cause **[[sedation]]**, **autonomic side effects** (like dry mouth), or **extrapyramidal symptoms** (like acute dystonia or tardive dyskinesia).

> **Mnemonic for 5-HT3 Antagonists Indications & Traits: "CPR - HD"**
> *   **C**hemotherapy-induced vomiting
> *   **P**ostoperative vomiting
> *   **R**adiation-induced vomiting
> *   **H**eadache (most common side effect)
> *   **D**izziness / **D**igestive upset (diarrhea/constipation)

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

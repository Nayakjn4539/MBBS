---
status: pending
tags: []
subject: Pharmacology
topic: Antiemetic, Prokinetic And Biliary Drugs
up: 812
---

# Palonosetron

#### Overview & Drug Class
* **Palonosetron** belongs to the pharmacological class of **[[5-HT3 Antagonists as Antiemetic-Prokinetics#5-HT3 Receptor Antagonists|5-HT3 receptor antagonists]]**.
* It is a potent **antiemetic agent** widely used in the management of severe nausea and vomiting.

#### Mechanism of Action
* **Palonosetron** selectively blocks **5-HT3 receptors** (serotonin receptors).
* These receptors are found centrally in the **chemoreceptor trigger zone** (**CTZ**) of the **medulla** and peripherally on **vagal afferent nerve terminals** in the **[[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]]**.
* By inhibiting the binding of serotonin (released by **enterochromaffin cells** due to emetogenic stimuli like chemotherapy or surgery) to these receptors, it prevents the transmission of emetic signals to the **emesis center**.

> [!warning] Diagram Alert
> Flowchart illustrating serotonin release in the GI tract, binding to 5-HT3 receptors on the vagal afferents and the CTZ, and the specific site of receptor blockade by Palonosetron

#### Distinctive Pharmacological Features
* **Long half-life**: The defining pharmacokinetic characteristic of **palonosetron** compared to other drugs in its class (such as **[[ondansetron]]** or **[[granisetron]]**) is its significantly prolonged terminal half-life.
* Because of this long half-life, **palonosetron** is uniquely helpful in managing **delayed emesis**, a common challenge in cancer treatment.

#### Clinical Indications
**Palonosetron** is highly effective in several clinical scenarios:
1. **Chemotherapy-induced nausea and vomiting** (**Antiemetic**): Extremely useful for both the acute and delayed phases of nausea and vomiting associated with cancer chemotherapy.
2. **Postoperative nausea and vomiting** (**PONV**): Used effectively to prevent or treat nausea resulting from surgical procedures and anesthetics.
3. **Radiation-induced nausea and vomiting**: Effective against nausea secondary to **upper abdominal irradiation**.

#### Dosage and Administration
**Palonosetron** is available in multiple formulations, including **tablets**, **oral solutions**, and **intravenous preparations**. 

| Indication | Preferred Route | Standard Adult Dose |
| :--- | :--- | :--- |
| **PONV** | **Intravenous injection** | 0.075 mg |
| **CINV** | **Intravenous injection** / **Oral administration** | Dosed per specific chemotherapy protocols (often in combination) |

*(Note: Dosages may be adjusted based on the specific clinical scenario and combination regimens).*

#### Combination Therapy
To achieve maximal efficacy against highly emetogenic triggers, **palonosetron** is often utilized in fixed-dose combinations or multi-drug regimens:
* **Netupitant**: An **NK1 receptor antagonist**. The combination of **palonosetron** and **netupitant** is an FDA-approved formulation specifically designed for the treatment of acute and delayed nausea and vomiting.
* **[[Dexamethasone]]**: A **corticosteroid**. The **palonosetron** plus **netupitant** regimen becomes highly effective when co-administered with **dexamethasone**.

#### Mnemonic
**"PAL" of the Oncology Patient**
* **P**rolonged half-life (The unique feature making it effective for *delayed* emesis).
* **A**ntagonizes **5-HT3 receptors**.
* **L**inks with **Netupitant** & **Dexamethasone** for ultimate **CINV** control.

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

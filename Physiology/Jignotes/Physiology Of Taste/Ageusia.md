---
status: pending
tags: []
subject: Physiology
topic: Physiology Of Taste
up: 1506
---

# Ageusia

**Ageusia** is the complete absence of the sense of taste (gustation). It is often evaluated alongside other taste detection abnormalities, as they frequently share similar etiologies and pathophysiological pathways. 

#### Related Taste Abnormalities
Before examining the causes of ageusia, it is helpful to distinguish it from other related taste disturbances:
*   **Hypogeusia**: Diminished or decreased taste sensitivity.
*   **[[Dysgeusia]]** (or **Parageusia**): An unpleasant, altered perception of taste (often described as metallic, salty, foul, or rancid).

#### Etiology and Pathophysiology
Ageusia and hypogeusia can arise from disruptions anywhere along the gustatory pathway, from the [[taste buds]] on the tongue to the central processing centers in the brain. 

| Category | Causes & Examples |
| :--- | :--- |
| **Nerve Damage** | Lesions or trauma to the **lingual nerve** (anterior two-thirds of the tongue) or the **[[glossopharyngeal nerve]]** (posterior one-third of the tongue). |
| **Neurological Disorders** | Vestibular schwannoma, **Bell palsy**, familial dysautonomia, and **[[multiple sclerosis]]**. |
| **Nutritional Deficiencies** | **Zinc deficiency** and **Vitamin B3 deficiency** (Niacin). |
| **Pharmacological / Iatrogenic** | Adverse side effects from various drugs, classically including chemotherapeutic agents like **[[cisplatin]]** and antihypertensives like **[[captopril]]**. |
| **Infectious Diseases** | Local oral infections or specific central infections such as **primary amebic meningoencephalopathy**. |
| **Lifestyle & Age** | **Tobacco abuse**, **poor oral hygiene**, and the natural aging process contribute significantly to diminished taste. |

> [!warning] Diagram Alert
> Flowchart showing the gustatory neural pathways (lingual and glossopharyngeal nerves) pointing out potential sites of damage or lesions that can lead to ageusia

#### Role of Neuromodulators
Taste disturbances can also occur when central neuromodulator levels are altered, specifically **[[serotonin]] (5-HT)** and **[[norepinephrine]] (NE)**, which are known to dictate taste thresholds. 
*   **Conditions:** Altered levels during states like anxiety or depression can manifest as taste abnormalities.
*   **Pharmacological impact:** Administration of a serotonin reuptake inhibitor reduces sensitivity to sweet (sucrose) and bitter (quinine) tastes, whereas a norepinephrine reuptake inhibitor specifically reduces the thresholds for bitter and sour tastes.

#### Clinical Management and Therapeutic Highlights
Because ageusia is primarily a symptom of an underlying defect, treatment targets the root cause:
1.  **Nutritional Correction:** The addition of **zinc supplements** to the patient's diet can completely correct the inability to taste in some individuals.
2.  **Oral Care:** Improving **oral hygiene** can resolve local receptor blockage or inflammation, restoring normal taste.
3.  **Medication Adjustments:** Discontinuing or substituting offending drugs (like captopril) if clinically feasible.

> **Mnemonic for Causes of Ageusia: "ZINC"**
> *   **Z**inc & Vitamin B3 deficiency
> *   **I**nfections & Iatrogenic (Drugs like Captopril/Cisplatin)
> *   **N**erve damage (Lingual, Glossopharyngeal) & Neurological (MS, Bell's)
> *   **C**igarettes (Tobacco abuse) & Care (Poor oral hygiene)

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

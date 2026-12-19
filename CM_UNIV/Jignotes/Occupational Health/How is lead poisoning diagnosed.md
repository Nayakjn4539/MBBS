---
status: pending
tags: []
subject: Community medicine
topic: Occupational Health
up: 534
---

# How is lead poisoning diagnosed

### Diagnosis of Lead Poisoning (Plumbism)

The diagnosis of occupational lead poisoning (also known as Plumbism, Saturnism, or Painter's Colic) is established through a triad of **history of exposure**, **clinical features**, and **laboratory investigations**.

#### 1. History of Exposure
A detailed occupational history is the cornerstone of diagnosis. Look for chronic exposure in the following industries:
*   Storage battery manufacturing
*   Glass manufacturing and ship building
*   Painting, printing, and pottery 
*   Automobile exhaust/gasoline exposure (non-occupational/environmental).

#### 2. Clinical Features
Clinical manifestations vary depending on whether the exposure is to inorganic or organic lead compounds. 

*   **Earliest Sign:** Facial pallor is the earliest and most consistent sign.
*   **Gastrointestinal:** Loss of appetite, obstinate constipation, and severe abdominal cramps (Lead colic).
*   **Oral Cavity:** ***Burtonian line*** (a characteristic blue lead-sulphide line on the gums, especially the upper jaw).
*   **Neurological (Lead Palsy):** Peripheral neuropathy typically presenting as extensor muscle weakness, leading to **wrist drop** or **foot drop**.
*   **Central Nervous System (Encephalopathy):** Insomnia, headache, mental confusion, delirium, and memory loss. *Note: CNS effects are predominantly caused by organic lead compounds (e.g., tetraethyl lead)*.

> **Mnemonic to remember the Clinical Picture of Lead Poisoning:**
> Think **P-L-U-M-B-I-S-M**
> *   **P** - **P**allor of the face (Earliest sign)
> *   **L** - **L**ead line (Burtonian blue line on gums)
> *   **U** - **U**rinary Coproporphyrin & ALA elevated
> *   **M** - **M**icrocytic hypochromic anemia
> *   **B** - **B**asophilic stippling of RBCs
> *   **I** - **I**ntestinal colic & constipation
> *   **S** - **S**tructural nerve damage (Wrist drop/Foot drop)
> *   **M** - **M**ental changes (Encephalopathy - organic lead)

#### 3. Laboratory Investigations
Laboratory tests provide quantitative indicators of exposure and absorption, confirming the diagnosis. 

| Laboratory Parameter | Diagnostic Cut-off / Finding | Clinical Significance |
| :--- | :--- | :--- |
| **Coproporphyrin in Urine (CPU)** | > 150 mcg/L | A highly useful **screening test** indicating exposure to lead. |
| **Amino Levulinic Acid in Urine (ALAU)** | > 5 mg/L | Clearly indicates lead **absorption** into the body. |
| **Lead in Blood** | > 70 mcg/100 ml | Critical threshold where **clinical symptoms typically appear**. |
| **Lead in Urine** | > 0.8 mg/L | Indicates significant lead exposure and absorption. |
| **Peripheral Blood Smear** | Basophilic Stippling (Punctate basophilia) | A highly sensitive parameter of the hematological response to lead toxicity. |

> [!warning] Diagram Alert
> Flowchart showing the diagnostic algorithm of lead poisoning: starting from Occupational Exposure History -> progressing to Clinical Screening (Facial pallor, Burtonian line) -> followed by Lab Screening (CPU & ALAU) -> ending in Confirmatory Tests (Blood Lead Levels >70 mcg/100ml)

#### 🔬 Clinical Relevance
*   **Organic vs. Inorganic Lead:** Inorganic lead compounds are generally absorbed via inhalation or ingestion and cause peripheral issues (anemia, colic, wrist drop). Organic lead compounds (like tetraethyl lead) are lipophilic, absorb directly through the intact skin, and heavily target the CNS, causing encephalopathy.
*   **Management & Chelating Agents:** Once diagnosed, further exposure must be prevented immediately. Medical management involves facilitating excretion using chelating agents like **D-penicillamine**, **Ca-EDTA**, or **BAL** (Dimercaprol). A saline purge is also administered to clear unabsorbed lead from the gastrointestinal tract.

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

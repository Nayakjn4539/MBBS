---
status: pending
tags: []
subject: Pharmacology
topic: Drugs For Constipation And Diarrhoea
up: 880
---
# Immunosuppressants as Anti Diarrheal Medications

### Role of Immunosuppressants in Diarrhoea Management

[[Immunosuppressants]] are not conventional anti-motility or anti-secretory agents and are not used for acute infectious diarrhea. Instead, they are specifically utilized to treat chronic, severe diarrhea caused by autoimmune and inflammatory mechanisms, most notably in [[Inflammatory Bowel Disease]] (IBD), which encompasses [[Ulcerative Colitis]] and [[Crohn's disease]]. By dampening the overactive immune response, these drugs heal the intestinal mucosa, thereby resolving the secondary symptom of diarrhea.

> [!warning] Diagram Alert
> flowchart showing the progression of inflammatory bowel disease treatment from aminosalicylates to corticosteroids and ultimately to immunosuppressants and biologics

---

### Key Immunosuppressant Agents Used in IBD

#### 1. [[Azathioprine]] and [[6-Mercaptopurine]] (6-MP)
These are structurally related purine antimetabolites. Azathioprine acts as a prodrug and is rapidly converted into 6-Mercaptopurine inside the body.
*   **Mechanism of Action:** They inhibit de novo purine synthesis, which significantly suppresses the proliferation of [[B lymphocytes]] and [[T lymphocytes]], reducing gut inflammation.
*   **Clinical Indications:** 
    *   Primarily used for the maintenance of remission in both Ulcerative Colitis and Crohn's disease.
    *   They act slowly and may take several weeks to months to exert their full clinical effect.
*   **Adverse Effects:**
    *   Bone marrow suppression (leukopenia, thrombocytopenia, anemia).
    *   Hepatotoxicity.
    *   Increased susceptibility to opportunistic infections.
    *   Gastrointestinal intolerance (nausea, vomiting).

#### 2. [[Methotrexate]]
A potent dihydrofolate reductase inhibitor that possesses both immunosuppressant and anti-inflammatory properties.
*   **Mechanism of Action:** Interferes with [[DNA Replication|DNA synthesis]] and cellular replication. In IBD, it has also been shown to suppress the expression of Tumor Necrosis Factor-alpha (TNF-α) in macrophages and monocytes.
*   **Clinical Indications:**
    *   Used as a second-line drug in severe Crohn's disease for patients who are unresponsive to or intolerant of Azathioprine.
    *   Usually administered via weekly parenteral therapy (subcutaneous or intramuscular injections) because its oral absorption is poor and unpredictable in severe intestinal disease.
*   **Adverse Effects:**
    *   Bone marrow depression (macrocytosis, megaloblastic anaemia).
    *   Hepatotoxicity (requires regular liver function monitoring).
    *   Mucositis and stomatitis.
    *   Alopecia.
    *   *Note:* Co-administration with oral [[Folic Acid|folic acid]] supplementation is highly recommended to minimize toxicity.

#### 3. [[Cyclosporine]]
A highly potent calcineurin inhibitor used only in strictly selected, severe cases.
*   **Mechanism of Action:** Inhibits the transcription of Interleukin-2 (IL-2) and other cytokines, strongly suppressing T-cell activation.
*   **Clinical Indications:**
    *   Used as an emergency rescue medication for severe Ulcerative Colitis patients who fail to improve with intravenous corticosteroid therapy.
    *   Acts rapidly (usually controls symptoms within 7-10 days) and serves as a temporary bridge therapy for 2-3 months until slower-acting maintenance drugs like Azathioprine can take full effect.
*   **Adverse Effects:**
    *   Nephrotoxicity (dose-limiting toxicity).
    *   [[Cardiovascular Diseases|Hypertension]].
    *   Neurotoxicity (tremors, seizures).
    *   Increased risk of severe infections.

---

### Summary of Immunosuppressants in IBD-Associated Diarrhoea

| Drug | Primary Indication in IBD | Route of Administration | Key Toxicities |
| :--- | :--- | :--- | :--- |
| **Azathioprine / 6-Mercaptopurine** | Maintenance of remission in UC and CrD | Oral | Bone marrow suppression, Hepatotoxicity |
| **Methotrexate** | Induction and maintenance in severe CrD | Subcutaneous, Intramuscular | Hepatotoxicity, Megaloblastic anaemia, Mucositis |
| **Cyclosporine** | Acute, severe, steroid-refractory UC (Bridge therapy) | Intravenous, Oral | Nephrotoxicity, Hypertension |

---

### Mnemonic for Immunosuppressants in IBD

To remember the main immunosuppressants used for severe IBD-induced diarrhea, remember that the bowel needs a "**MAC**" truck to stop the inflammation:
*   **M** - **Methotrexate**
*   **A** - **Azathioprine**
*   **C** - **Cyclosporine**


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

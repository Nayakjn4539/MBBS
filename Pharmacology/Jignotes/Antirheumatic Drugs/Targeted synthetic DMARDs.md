---
status: pending
tags: []
subject: Pharmacology
topic: Antirheumatic Drugs
up: 192
---
# Targeted synthetic DMARDs

### Targeted Synthetic DMARDs (tsDMARDs)

#### Overview
Targeted synthetic DMARDs are a newer class of orally administered, small-molecule disease-modifying antirheumatic drugs used in the management of [[Orthopaedics/Jignotes/Joint Disorders/Rheumatoid Arthritis]] (RA). Unlike Biological DMARDs, which are large protein molecules that target extracellular cytokines or cell-surface receptors and require parenteral administration, targeted synthetic DMARDs are designed to enter the cell and block specific intracellular enzymatic pathways involved in the immune and inflammatory responses.

#### Mechanism of Action
*   **Primary Target:** These drugs act predominantly as **Janus kinase inhibitors** (commonly referred to as JAK inhibitors or "jakinibs").
*   **Pathway Blockade:** They bind to and interfere with the intracellular **JAK-STAT signaling pathway**.
*   **Effect:** By disrupting this signaling cascade, they block DNA transcription, which subsequently inhibits the production of inflammatory mediators and prevents the release of multiple [[Cytokines|cytokines]] that drive joint inflammation and destruction.

#### Drugs in this Class
The prominent members of the JAK inhibitors class include:
1.  **Tofacitinib**
2.  **Baricitinib**
3.  **Upadacitinib**

*Mnemonic to remember JAK inhibitors:* **TUB**
*   **T** - Tofacitinib
*   **U** - Upadacitinib
*   **B** - Baricitinib

---

#### 1. Tofacitinib
*   **Specificity:** It is primarily an inhibitor of the JAK-1 kinase and JAK-3 kinase enzymes.
*   **Indications:** Approved for the treatment of severe cases of Rheumatoid Arthritis that do not respond adequately to conventional synthetic DMARDs like [[Methotrexate]].
*   **Route and Dose:** Administered orally. The standard dose is 5 mg twice a day (BD).
*   **Combination Therapy Guidelines:** 
    *   It can be used alone as monotherapy or concurrently with Methotrexate.
    *   *Contraindication:* It should **never** be combined with potent immunosuppressants like [[Azathioprine]], [[Cyclosporine]], or Biological DMARDs due to the risk of profound and dangerous immunosuppression.

#### 2. Baricitinib and Upadacitinib
*   These are also orally administered JAK inhibitors that function similarly to Tofacitinib and are utilized in the management of active Rheumatoid Arthritis.

---

#### Adverse Effects of JAK Inhibitors
Due to the broad systemic role of the JAK-STAT signaling pathway in normal immune function and hematopoiesis, its inhibition can lead to several adverse effects:
*   **Infections:** Significant susceptibility to respiratory infections and a major risk for the flaring or reactivation of latent [[Tuberculosis]].
*   **Hematological:** Bone marrow suppression leading to [[Definition and Classification of Anemia|Anaemia]].
*   **Hepatic:** Potential for liver damage (elevated hepatic transaminases).
*   **Gastrointestinal:** [[Diarrhoea]].
*   **Neurological:** Headache and insomnia.
*   **Cardiovascular:** [[Cardiovascular Diseases|Hypertension]].

> [!warning] Diagram Alert
> Flowchart illustrating the intracellular JAK-STAT signaling pathway and the exact site of enzyme blockade by Tofacitinib, Baricitinib, and Upadacitinib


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

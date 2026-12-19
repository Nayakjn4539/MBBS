---
status: pending
tags: []
subject: Pharmacology
topic: Immunosuppressants
up: 1324
---

# Everolimus

**Overview**
Everolimus is a potent, orally active mTOR inhibitor that acts as an immunosuppressant and an antineoplastic agent. As a newer congener of [[sirolimus]], it shares a similar mechanism of action and adverse effect profile but offers distinct pharmacokinetic advantages, including more consistent oral absorption.

> [!warning] Diagram Alert
> Flowchart depicting the mechanism of action of everolimus inhibiting the mTOR signaling pathway, leading to the suppression of T-cell proliferation and the inhibition of tumour cell angiogenesis and growth

**Mechanism of Action**
*   Everolimus functions by binding to an intracellular protein and subsequently inhibiting mTOR (mammalian target of rapamycin).
*   **In Immunology:** Inhibition of mTOR blocks the critical intracellular signaling pathways required for T-cell and B-cell responses to [[Cytokines|cytokines]] (such as interleukin-2), effectively arresting lymphocyte proliferation and preventing immune-mediated organ rejection.
*   **In Oncology:** By inhibiting the mTOR pathway, everolimus suppresses tumour cell division, cellular metabolism, and tumour [[angiogenesis]].

**Pharmacokinetics**
*   **Route of Administration:** Administered orally.
*   **Absorption:** It is better absorbed via the oral route and possesses more consistent bioavailability compared to its predecessor, sirolimus.
*   **Half-Life:** It has a shorter half-life of approximately 40 hours. This allows steady-state plasma levels to be reached much earlier, facilitating easier dose titration and management.

**Clinical Indications and Dosage**
Everolimus is utilized in both transplant medicine and oncology, with dosages specifically tailored to the indication:

| Category | Indication | Standard Dosage |
| :--- | :--- | :--- |
| **[[Organ Transplantation]]** | Prophylaxis of kidney transplant rejection and liver transplant rejection. | 0.5–1 mg BD (twice daily). |
| **Oncology** | Advanced renal cell carcinoma. | 5–10 mg daily. |
| | Hormone receptor-positive breast cancer that is HER-2 negative. | 5–10 mg daily. |
| | [[Pancreatic neuroendocrine tumours]]. | 5–10 mg daily. |
| | Refractory mantle cell lymphoma. | 5–10 mg daily. |

*Commercially available preparations include **CERTICAN** (0.25 mg, 0.5 mg, 0.75 mg tablets) for transplant prophylaxis, and **AFINITOR** or **EVERTOR** (5 mg, 10 mg tablets) for cancer therapy.*

**Adverse Effects**
Because it is a structural congener of sirolimus, everolimus exhibits a highly similar toxicity and adverse effect profile:
*   **Haematological:** Bone marrow suppression, most notably manifesting as [[Drug Induced Thrombocytopenia|thrombocytopenia]].
*   **Metabolic:** Elevations in serum lipids (hyperlipidaemia/hypercholesterolaemia) are common.
*   **Gastrointestinal:** [[Diarrhoea]].
*   **Hepatic & Pulmonary:** Risk of liver damage and non-infectious pneumonitis.
*   **Surgical:** Its potent anti-proliferative actions can significantly impair [[Wound Healing and Tissue repair|wound healing]].
*   *Note:* Unlike calcineurin inhibitors (such as [[cyclosporine]] or [[tacrolimus]]), everolimus is generally not nephrotoxic, which makes it a valuable option in renal-sparing immunosuppressive regimens.

**Drug Interactions**
*   Everolimus has a high drug interaction potential similar to sirolimus. Care must be taken when co-administering with strong inhibitors or inducers of hepatic microsomal enzymes (like CYP3A4), as these will significantly alter the plasma concentration of the drug. 

**Mnemonic**
To easily recall the core features of **EVEROLIMUS**:
*   **E** - Endocrine tumours (pancreatic)
*   **V** - Vascular/Renal cancer
*   **E** - Employs mTOR inhibition
*   **R** - Rejection prophylaxis (liver and kidney)
*   **O** - Oral administration (with consistent bioavailability)
*   **L** - [[Lipids]] are elevated
*   **I** - Impairs wound healing
*   **M** - Marrow suppression (Thrombocytopenia)
*   **U** - Useful in [[Breast cancer]] (HR+, HER2-)
*   **S** - Shorter half-life than sirolimus (40 hours)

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

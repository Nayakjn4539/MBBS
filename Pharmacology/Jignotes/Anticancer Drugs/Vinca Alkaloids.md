---
status: pending
tags: []
subject: Pharmacology
topic: Anticancer Drugs
up: 1270
---

# Vinca Alkaloids

### Classification and Origin
Vinca Alkaloids are a class of plant-derived antineoplastic agents (originally extracted from the periwinkle plant, *Catharanthus roseus*). They are classified as **[[microtubule damaging agents]]** or **mitotic inhibitors**.

The major drugs in this class include:
*   **[[Vincristine]]** (Oncovin)
*   **[[Vinblastine]]**
*   **[[Vinorelbine]]** (a semi-synthetic analogue)
*   **Vindesine**

### Mechanism of Action
Vinca Alkaloids are **cell-cycle specific** drugs that act primarily during the **[[Cell Cycle|M phase]]** (mitosis).
1.  They bind specifically to the microtubular protein **tubulin** in dimeric form.
2.  This binding prevents the polymerization and assembly of [[microtubules]].
3.  The disruption of microtubule dynamics prevents the formation of an intact mitotic spindle.
4.  Chromosomes fail to move apart during mitosis, leading to **metaphase arrest** and subsequent [[apoptosis]] (cell death).

> [!warning] Diagram Alert
> Cell cycle illustrating the stages of mitosis and the specific site of action where Vinca alkaloids bind to tubulin to prevent microtubule polymerization and cause metaphase arrest

### Pharmacokinetics and Resistance
*   **Administration:** Given via intravenous injection (IV) or infusion. 
    *   *Crucial Warning:* **Intrathecal administration** of vinca alkaloids is strictly contraindicated and generally results in fatal neurotoxicity.
*   **Metabolism & Excretion:** Extensively metabolized in the liver by the **cytochrome P450 system** (specifically CYP3A4) and primarily excreted in the [[bile]] and feces. 
    *   *Dose Adjustment:* Required in patients with hepatic impairment or elevated serum [[bilirubin]].
*   **Mechanism of Resistance:** Tumor cells rapidly develop resistance primarily via increased expression of the **P-glycoprotein (P-gp)** efflux pump (a product of the MDR-1 gene), which actively pumps the drug out of the target cells. Cross-resistance occurs with other natural product anticancer drugs.

### Comparison of Individual Agents

| Feature | Vincristine | Vinblastine | Vinorelbine |
| :--- | :--- | :--- | :--- |
| **Primary Therapeutic Uses** | [[Acute lymphoblastic leukemia]] (ALL) in children, Hodgkin's lymphoma (MOPP regimen), [[Non-Hodgkin lymphoma]] (CHOP/R-CHOP regimen), [[Wilm's tumours\|Wilms tumor]], [[Ewing sarcoma]], [[neuroblastoma]]. | Hodgkin's lymphoma (ABVD regimen), testicular carcinoma (with bleomycin & cisplatin), [[breast cancer]], [[Kaposi sarcoma]]. | Advanced non-small cell lung cancer (NSCLC), advanced [[breast carcinoma]], ovarian carcinoma. |
| **Dose-Limiting Toxicity** | **Peripheral neuropathy** | **Myelosuppression** (primarily leukopenia) | **[[Neutropenia]]** |
| **Bone Marrow Effect** | Very mild / Minimal | Prominent / Severe | Prominent |
| **Neurotoxicity** | Severe | Mild | Mild |

### Adverse Effects & Toxicity
While they share a mechanism of action, their toxicity profiles differ significantly.

**1. Neurological Toxicity (Most prominent with Vincristine)**
*   **Peripheral neuropathy**: Symmetrical sensory impairment, paraesthesia, loss of reflexes, foot drop, and motor weakness.
*   **Autonomic neuropathy**: Manifests as [[postural hypotension]], constipation, [[paralytic ileus]], and [[urinary retention]]. Prophylactic [[laxatives]] are often required.
*   Cranial nerve palsies, ataxia, and rarely seizures.

**2. Hematological Toxicity (Most prominent with Vinblastine and Vinorelbine)**
*   **Myelosuppression**: Decreased production of blood cells, leading to severe [[leukopenia]] and neutropenia.

**3. Other Toxicities**
*   **Extravasation injuries**: All vinca alkaloids are potent **vesicants**. If they leak out of the vein during IV administration, they cause severe phlebitis, local [[tissue necrosis]], painful irritation, and ulceration.
*   **Syndrome of inappropriate secretion of ADH (SIADH)**: Leading to fluid retention and [[hyponatremia]] (mainly seen with vincristine and vinblastine).
*   Reversible **[[Alopecia Areata|alopecia]]** (hair loss).
*   Gastrointestinal disturbances: Nausea, vomiting, and [[Epidemiology & control of acute diarrheal disease|diarrhea]].

### High-Yield Mnemonics

> **VinC**ristine vs. **VinB**lastine Toxicity:
> *   **VinC**ristine causes **C**NS toxicity (Neuropathy, paralytic ileus) but spares the bone marrow.
> *   **VinB**lastine **B**lasts the **B**one marrow (Myelosuppression).

> **O** in CHOP and MOPP regimens:
> *   Vincristine was formerly marketed under the trade name **Oncovin**, which provides the "**O**" in classic chemotherapy regimens like CHOP (for non-Hodgkin lymphoma) and MOPP (for Hodgkin's lymphoma).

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

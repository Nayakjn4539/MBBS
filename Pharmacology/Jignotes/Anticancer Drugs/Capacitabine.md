---
status: pending
tags: []
subject: Pharmacology
topic: Anticancer Drugs
up: 1265
---

# Capacitabine

### Overview of Capecitabine
Capecitabine is an orally active prodrug of the cytotoxic antimetabolite [[5-fluorouracil]] (5-FU). It acts as a pyrimidine antagonist and is utilized predominantly in the treatment of solid tumors. By exploiting the specific enzymatic profiles of certain cancer cells, it provides targeted cytotoxicity while offering the convenience of oral dosing.

### Mechanism of Action
Capecitabine exerts its antineoplastic activity through a multi-step enzymatic conversion process that ultimately disrupts [[DNA Replication|DNA synthesis]] and [[Inhibitors of RNA Synthesis\|RNA synthesis]]:
1. **Absorption & Hepatic Conversion:** Following oral administration, it is absorbed and converted in the liver to 5'-deoxy-5-fluorocytidine (5'-dFCR).
2. **Intermediate Formation:** This is subsequently converted to 5'-deoxy-5-fluorouridine (5'-dFUR). 
3. **Targeted Activation:** Once taken up by cells, 5'-dFUR is hydrolyzed into the active compound, 5-fluorouracil (5-FU), by the enzyme thymidine phosphorylase. 
4. **Tumor Selectivity:** Many breast cancer cells and colorectal cancer cells express abnormally high quantities of thymidine phosphorylase. This leads to a higher concentration of active 5-fluorouracil directly within the tumor microenvironment, selectively enhancing tumor toxicity while sparing normal tissues. 

> [!warning] Diagram Alert
> flowchart showing the metabolic pathway of capecitabine conversion to 5-fluorouracil via intermediates 5-dFCR and 5-dFUR catalyzed by thymidine phosphorylase

### Indications and Clinical Uses
Capecitabine is highly effective against specific solid organ malignancies:
* **[[Colorectal Carcinoma]]:** Frequently used as a primary or adjunct therapy in metastatic colorectal cancer, often in a combined regimen with [[oxaliplatin]].
* **[[Breast Carcinoma]]:** Utilized as a second-line treatment for metastatic breast cancer, commonly combined with [[docetaxel]]. It is also highly effective when used alongside tucatinib and [[trastuzumab]] for the management of HER2-positive metastatic breast cancer.

### Dosage and Administration
* **Route:** Oral administration.
* **Standard Dosing Cycle:** The typical dose is 1250 mg/mÂ² administered twice a day (totaling 2.5 g/mÂ² daily).
* **Schedule:** The medication is taken with food daily for 14 days (2 weeks), followed by a 1-week rest period. This creates a standard 3-week (21-day) treatment cycle. 

### Adverse Effects
The adverse effect profile of capecitabine differs notably from continuous intravenous 5-fluorouracil therapy:

| Adverse Effect | Clinical Presentation & Management | Frequency / Severity |
| :--- | :--- | :--- |
| **Hand-foot syndrome** | Also known as palmar-plantar erythrodysesthesia. Presents with bright red discoloration, peeling, and severe pain in the extremities. *Prophylaxis:* [[Vitamin B6]] ([[Vitamin B6\|pyridoxine]]) is often administered to prevent this complication. | Highly prominent / Dose-limiting |
| **[[Acute Diarrhoeal Diseases\|Diarrhea]]** | Can be severe and requires aggressive hydration and anti-diarrheal management. | Prominent |
| **Bone marrow depression** | Myelosuppression causing [[neutropenia]] and [[Definition and Classification of Anemia\|anemia]]. | Less marked (compared to IV 5-FU) |
| **Mucositis** | Inflammation and ulceration of the digestive tract lining. | Less marked |

### Pharmacogenetics & Precautions
* **DPYD Gene Polymorphism:** Capecitabine is contraindicated or requires drastic dose adjustments in patients with variants in the DPYD gene. This gene encodes dihydropyrimidine dehydrogenase, the primary enzyme responsible for the catabolism of 5-fluorouracil. Patients with this deficiency are at high risk for severe, potentially fatal drug toxicity.

***

**Mnemonic to remember Capecitabine features:**
**CAPE**
**C** - **C**olorectal & breast cancers (Main indications)
**A** - **A**dministered orally
**P** - **P**rodrug of 5-FU (Activated by thymidine **P**hosphorylase)
**E** - **E**xtremities affected (Hand-foot syndrome)

---

```dataviewjs
const current = dv.current();

// 1. TEMPLATE PROTECTION
if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);

    // 2. CHECK FOR VALID NUMBER
    if (!isNaN(upValue)) {
        
        // 3. GET SUBJECT FOLDER
        const subjectFolder = current.file.folder.split("/")[0];

        // 4. FETCH AND SORT NOTES
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        // 5. FIND NEIGHBORS
        const currentIndex = series.findIndex(p => p.file.path === current.file.path);

        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        // 6. RENDER CLICKABLE LINKS (Pure Markdown)
        let nav = "---\n**";
        
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }

        // Add spacing and a divider between the links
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

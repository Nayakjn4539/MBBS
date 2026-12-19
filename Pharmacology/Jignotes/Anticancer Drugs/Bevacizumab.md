---
status: pending
tags: []
subject: Pharmacology
topic: Anticancer Drugs
up: 1308
---

# Bevacizumab

### Overview and Classification
Bevacizumab is a recombinant, humanized monoclonal antibody used extensively in cancer chemotherapy. It belongs to a specialized class of antineoplastic drugs known as targeted therapy and acts specifically as an [[angiogenesis inhibitor]]. 

### Mechanism of Action
The rapid growth of solid tumors relies heavily on [[angiogenesis]] (the formulation of new [[blood vessels]]) to supply nutrients and oxygen. Bevacizumab directly disrupts this process through the following steps:
* **Target Binding:** It binds directly to the circulating vascular endothelial growth factor (VEGF), a major driver of tumor angiogenesis.
* **Receptor Blockade:** By neutralizing VEGF, it prevents the ligand from interacting with the VEGF receptor on the surface of [[Mechanisms maintining Fluidity of Blood|endothelial cells]].
* **Interruption of Signaling:** This blockade interrupts angiogenic signaling pathways, preventing neovascularization.
* **Synergy with Cytotoxic Drugs:** Inhibition of angiogenesis normalizes tumor blood flow and interstitial pressure. This normalization improves the targeted delivery of concurrently administered cytotoxic drugs directly into the tumor cells.

> [!warning] Diagram Alert
> mechanism of action of bevacizumab binding to circulating vegf and preventing activation of endothelial cell receptors to halt tumor angiogenesis

### Pharmacokinetics & Administration
* **Route of Administration:** Administered via intravenous infusion.
* **Infusion Duration:** The infusion is typically administered over 30 to 90 minutes.
* **Dosing Frequency:** Generally administered every 2 to 3 weeks, depending on the specific chemotherapy regimen.
* **Standard Dose:** 5 to 10 mg/kg.
* **Brand Name:** Frequently marketed under the trade name AVASTIN.

### Therapeutic Indications
Bevacizumab is rarely used as a monotherapy for cancer; it is most effective when combined with conventional chemotherapeutic agents.

| Condition | Clinical Notes & Drug Combinations |
| :--- | :--- |
| **Metastatic colorectal cancer** | First-line indication; commonly combined with [[5-fluorouracil]] ([[5-Fluorouracil\|5-FU]]) to improve survival. |
| **Non-small cell lung cancer (NSCLC)** | Added to conventional [[Chemotherapy of Multi-bacillary Leprosy\|chemotherapy]] regimens to improve overall survival rates. |
| **[[Breast cancer]]** | Used for metastatic presentations in combination with standard cytotoxic agents. |
| **Clear cell renal carcinoma** | Highly effective for advanced renal cell cancer. |
| **Glioblastoma** | Used as an adjunct therapy to improve survival. |
| **[[Hepatocellular carcinoma]]** | Demonstrates clinical efficacy in specific advanced liver malignancies. |
| **[[Neurofibromatosis]]** | Can reverse [[Sensorineural Deafness\|deafness]] caused by the growth-inhibitory effects associated with the disease. |

### Adverse Effects and Toxicity
Because VEGF plays an important role in maintaining normal vascular homeostasis and wound healing, inhibiting it leads to a unique profile of [[Tricyclic Antidepressants - Predominantly NA reuptake Inhibitors#Adverse Drug Reactions|adverse drug reactions]]:

* **Cardiovascular Complications:**
  * **[[Cardiovascular Diseases|Hypertension]] (Rise in BP):** One of the most common dose-limiting side effects.
  * **Arterial thromboembolism:** Increased risk of clot formation, which can lead to life-threatening [[Myocardial Infarction)|myocardial infarction]] (heart attack) and [[Stroke and Rheumatic Heart Disease|stroke]].
  * **[[Heart failure]]:** May precipitate or worsen ventricular dysfunction.
* **Bleeding Abnormalities:** Due to vessel injury, patients may experience [[Vitamin K|epistaxis]] (nose bleeds), rectal bleeding, and other severe internal haemorrhages.
* **Renal Toxicity:** Manifests primarily as [[proteinuria]].
* **Gastrointestinal Complications:** High risk for fatal gastrointestinal perforations.
* **Tissue Repair:** Causes profound healing defects; thus, surgery must be delayed if the patient is on this medication.

### Clinical Monitoring Requirements
Patients receiving bevacizumab require strict monitoring during and between infusion cycles:
1. Frequent assessment of [[blood pressure]] to detect and manage hypertension.
2. Regular urinalysis to monitor for urine protein (proteinuria).
3. Close clinical observation for signs and symptoms of bleeding or thromboembolism.

### Mnemonic for Bevacizumab
To easily remember the core concepts and high-yield side effects of Bevacizumab, remember the acronym **BEVAC**:
* **B**leeding & **B**lood pressure (Hypertension)
* **E**mbolism (Arterial thromboembolism)
* **V**EGF inhibitor 
* **A**ngiogenesis blocked
* **C**olorectal cancer & **C**utaneous healing defects (delayed wound healing)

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

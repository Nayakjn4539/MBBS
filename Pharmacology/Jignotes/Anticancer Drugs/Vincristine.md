---
status: pending
tags: []
subject: Pharmacology
topic: Anticancer Drugs
up: 1271
---

# Vincristine

Vincristine (also known by its former trade name, Oncovin) is a potent antineoplastic agent classified under the microtubule-damaging agents. It is a purified vinca alkaloid extracted from the periwinkle plant. 

#### Mechanism of Action
* **Target:** Vincristine acts as a mitotic inhibitor by targeting tubulin, a key microtubular protein.
* **Action:** It binds to tubulin and prevents its polymerization, which halts the normal assembly of [[microtubules]]. 
* **Cellular Effect:** The failure to form a functional mitotic spindle severely interferes with normal cytoskeletal function, leading to metaphase arrest where the chromosomes fail to separate. 
* **Cell Cycle Specificity:** Because its primary disruptive action occurs during mitosis, vincristine is highly specific to the [[Cell Cycle|M phase]] of the cell cycle. 

> [!warning] Diagram Alert
> diagram showing the normal cell cycle highlighting the M phase, alongside a cellular illustration of tubulin dimers failing to polymerize into microtubules due to vincristine binding, resulting in metaphase arrest

#### Pharmacokinetics and Administration
* **Route of Administration:** It is administered strictly via the intravenous (IV) route. *Warning: Intrathecal administration of vincristine is absolutely contraindicated and may result in death*.
* **Metabolism:** The drug is extensively metabolized in the liver by the cytochrome P450 microsomal enzyme system.
* **Excretion:** It is primarily excreted into the bile and eliminated through the gut (feces). 
* **Dose Adjustments:** Due to its hepatic metabolism and biliary excretion, doses must be reduced in patients with impaired hepatic function or elevated plasma bilirubin.

#### Therapeutic Uses
Vincristine is rarely used as a standalone treatment; it is a staple in several combination chemotherapy protocols. 
* **Leukemias:** It is highly efficacious and a drug of choice for inducing remission in childhood acute lymphoblastic leukemia (ALL). It is also indicated in [[acute myeloid leukemia]].
* **Lymphomas:** It is a vital component of the CHOP regimen (Cyclophosphamide, Hydroxydaunorubicin, Oncovin/Vincristine, Prednisone) for large-cell [[Non-Hodgkin lymphoma|Non-Hodgkin's lymphoma]]. It is also utilized in the MOPP regimen for Hodgkin's lymphoma.
* **Pediatric Solid Tumors:** It is widely used in children for malignancies such as [[Wilm's tumours|Wilms tumor]], [[neuroblastoma]], Ewing soft-tissue sarcoma, and [[rhabdomyosarcoma]].
* **Other Carcinomas:** It exhibits activity against lung cancer, [[breast cancer]], and cervical tumors.

#### Adverse Effects and Toxicity
* **Neurological Toxicity:** This is the major dose-limiting toxicity of the drug. It causes severe [[Inherited Peripheral Neuropathy|peripheral neuropathy]], presenting as paresthesia, loss of deep tendon reflexes, and muscle weakness. It can also cause ataxia, cranial nerve palsies, and seizures.
* **Autonomic Dysfunction:** Patients commonly experience autonomic neuropathy that manifests as orthostatic hypotension, [[urinary retention]], and severe [[constipation]] or [[paralytic ileus]]. Prophylactic laxatives are often required during therapy.
* **Hematological:** Uniquely among classic cytotoxic drugs, vincristine possesses only minimal or mild myelosuppression (bone marrow depression), making it an excellent candidate for combination therapies with highly myelosuppressive drugs.
* **Endocrine:** It is known to trigger the Syndrome of Inappropriate Antidiuretic Hormone Secretion (SIADH).
* **Dermatological:** Causes reversible [[Alopecia Areata|alopecia]] (hair loss).
* **Local Tissue Damage:** It is a powerful vesicant. Extravasation during IV infusion can lead to severe local cellulitis, painful irritation, and tissue necrosis.

#### Comparison: Vincristine vs. Vinblastine
While structurally similar [[vinca alkaloids]], their toxicity profiles diverge significantly, dictating their separate clinical uses.

| Feature | Vincristine | [[Vinblastine]] |
| :--- | :--- | :--- |
| **Primary Toxicity** | Dose-limiting neurotoxicity | Dose-limiting myelosuppression |
| **Bone Marrow Effect** | Minimal/Mild | Severe/Prominent |
| **Autonomic Effects** | Severe constipation / paralytic ileus | Less prominent |
| **Typical Regimen Use** | CHOP regimen for Non-Hodgkin's | ABVD regimen for Hodgkin's |

#### Mnemonic for Vincristine Toxicity 
To remember the unique side-effect profile and indications for Vincristine, remember its brand name **ONCOVIN**:
* **O** - **O**rthostatic hypotension / **O**ptic neuropathy
* **N** - **N**europathy (Peripheral, dose-limiting)
* **C** - **C**onstipation / Cranial nerve palsies
* **O** - **O**utside the vein is bad! (Extravasation causes necrosis)
* **V** - **V**ery little myelosuppression (bone marrow sparing)
* **I** - **I**nappropriate ADH secretion (SIADH)
* **N** - **N**eoplasms of children (ALL, Wilms tumor, Neuroblastoma)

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

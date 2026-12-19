---
status: pending
tags: []
subject: Pathology
topic: Peripheral Nerves And Skeletal Muscles
up: 995
---

# Systemic Autoimmune Neuropathy

### Primary Autoimmune Neuropathies

#### [[Guillain-Barré Syndrome - Acute Inflammatory Demyelinating Polyneuropathy|Guillain-Barré Syndrome]] (GBS)
Guillain-Barré syndrome is an acute, life-threatening polyradiculoneuropathy that manifests as rapidly progressive ascending motor weakness.
*   **Etiology & Triggers:** Often triggered by antecedent infections, including viral infections such as [[Epstein-Barr virus]] (EBV) which causes [[infectious mononucleosis]]. 
*   **Pathogenesis:** Autoimmune attack against peripheral nerve [[Signal Transmission in Myelinated Fibers|myelin]] or axons. 
*   **Diagnostic Findings:** 
    *   The classic hallmark on [[cerebrospinal fluid]] (CSF) examination is **albuminocytologic dissociation**. 
    *   This is defined as a significant increase in CSF proteins without a corresponding significant increase in cell count (i.e., normal or mildly elevated leukocytes).

#### [[Chronic Inflammatory Demyelinating Polyneuropathy]] (CIDP)
CIDP is considered the chronic counterpart to GBS, characterized by a chronic, relapsing-remitting, or progressive course of immune-mediated demyelination.
*   **Diagnosis & Morphology:** A nerve biopsy is often utilized in the diagnostic workup. 
*   **Microscopic Feature:** The pathognomonic finding on electron microscopy or histopathology is the **onion skin appearance**. This represents concentric, laminated thickening of the Schwann cell processes and [[Alveolar-Capillary Membrane|collagen]] around the axon due to repeated episodes of demyelination and remyelination.

*Mnemonic for conditions showing an onion skin appearance on pathology:* **M**y **P**eripheral **N**erve **C**an **E**xhibit **T**hickening
*   **M**alignant hypertension
*   **P**rimary sclerosing cholangitis
*   **N**erve biopsy in **C**IDP
*   **E**wing's sarcoma (on X-ray)
*   **T**ay-Sachs disease (on electron microscopy)

---

### Neuropathies Associated with Systemic Autoimmune Diseases

Several multi-organ autoimmune and connective tissue disorders frequently manifest with secondary injury to the [[peripheral nervous system]].

*   **[[Systemic Lupus Erythematosus]] (SLE):** Peripheral neuropathy is a recognized neurologic complication, occurring in approximately 15% of SLE patients.
*   **[[Sjögren Syndrome]]:** Characterized by autoimmune destruction of exocrine glands, roughly one-third of patients develop extraglandular disease which prominently includes peripheral neuropathy, along with synovitis and pulmonary fibrosis.
*   **[[Polyarteritis Nodosa]] (PAN):** A systemic necrotizing vasculitis that affects medium and small muscular arteries. Ischemic damage to the vasa nervorum (blood vessels supplying peripheral nerves) frequently presents as peripheral neuritis or mononeuritis multiplex.

> [!warning] Diagram Alert
> Flowchart illustrating the pathogenesis of vasculitic neuropathy: Immune complex deposition -> Fibrinoid necrosis of vasa nervorum -> Ischemic injury to peripheral nerves -> Mononeuritis multiplex

---

### Paraneoplastic Neuropathies

[[Hepatocellular Carcinoma#Paraneoplastic Syndromes|Paraneoplastic syndromes]] are symptom complexes in cancer patients that are not directly caused by the physical mass of the primary tumor or its metastases. 
*   **Pathogenesis:** These are immune-mediated. Tumor cells ectopically express antigens normally restricted to the neuromuscular system. The host's immune system recognizes these as foreign, generating T-cell responses and autoantibodies that cross-react with normal neuronal cell antigens, leading to tissue damage.
*   **Clinical Presentation:** Manifestations include [[peripheral neuropathies]], [[Rabies|encephalitis]], cortical cerebellar degeneration, and myasthenic syndrome (e.g., Lambert-Eaton syndrome).
*   **Association:** Highly associated with [[Small Cell carcinoma lung#Small Cell Carcinoma of the Lung|small cell carcinoma of the lung]].

---

### Amyloid Neuropathy and Plasma Cell Dyscrasias

The deposition of misfolded proteins (amyloid) in the peripheral nerves or direct tumor infiltration can cause severe neuropathy.

*   **[[Multiple Myeloma]]:** Patients frequently develop myeloma neuropathy. This occurs via direct infiltration of the nerve trunk roots by neoplastic plasma cells, yielding a non-specific polyneuropathy. Additionally, ~10% of these patients develop primary systemic amyloidosis ([[Amyloidosis|AL amyloid]]), which can deposit in nerves. 
*   **Familial Amyloidotic Polyneuropathy:** A heredofamilial form of localized or systemic amyloidosis. It is driven by mutations in the transthyretin gene, leading to ATTR amyloid deposition specifically within peripheral nerves and autonomic nerves. 
*   **Dialysis-Associated Amyloidosis:** Long-term hemodialysis leads to poor clearance of β2-microglobulin, which deposits as Aβ2M amyloid. This prominently deposits in the carpal ligament of the wrist, leading to compression of the median nerve and resulting in [[carpal tunnel syndrome]].

### Summary Table of Systemic Autoimmune/Immune-Mediated Neuropathies

| Disease/Condition | Primary Pathologic Finding/Mechanism | Associated Biomarker/Feature |
| :--- | :--- | :--- |
| **Guillain-Barré Syndrome** | Autoimmune demyelination post-infection | Albuminocytologic dissociation in CSF |
| **CIDP** | Chronic cycles of demyelination/remyelination | Onion skin appearance on nerve biopsy |
| **Polyarteritis Nodosa** | Necrotizing vasculitis of vasa nervorum | Peripheral neuritis / Mononeuritis multiplex |
| **Sjögren Syndrome** | Extraglandular autoimmune inflammation | Dry eyes/mouth + Peripheral neuropathy |
| **[[Paraneoplastic Syndrome]]** | Cross-reacting antibodies against neuronal antigens | Associated with small cell lung carcinoma |
| **Familial Amyloidotic Polyneuropathy** | Accumulation of mutated host protein | Mutant transthyretin (ATTR) |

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

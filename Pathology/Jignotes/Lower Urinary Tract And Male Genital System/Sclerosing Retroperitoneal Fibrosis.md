---
status: pending
tags: []
subject: Pathology
topic: Lower Urinary Tract And Male Genital System
up: 733
---

# Sclerosing Retroperitoneal Fibrosis

### Sclerosing Retroperitoneal Fibrosis (Ormond Disease)

*(Note: The comprehensive pathological details below are drawn from standard external medical literature to fully answer your query, as the provided sources only briefly list idiopathic retroperitoneal fibrosis as a tumour-like lesion related to the peritoneum. Please independently verify this supplementary information.)*

**Definition**
Sclerosing Retroperitoneal Fibrosis (also known as Ormond disease) is an uncommon fibro-inflammatory disorder characterized by the development of a dense fibrotic mass in the retroperitoneum. It typically surrounds and compresses retroperitoneal structures, most notably the [[ureters]], leading to secondary obstructive uropathy.

**Aetiology and Classification**
The condition is broadly divided into two categories based on the underlying cause:

*   **Primary (Idiopathic) Retroperitoneal Fibrosis (~70% of cases):**
    *   Historically termed Ormond disease.
    *   Now widely recognized as part of the spectrum of **IgG4-related disease (IgG4-RD)**, a systemic immune-mediated fibro-inflammatory condition.
*   **Secondary Retroperitoneal Fibrosis (~30% of cases):**
    *   **Drugs:** Historically associated with methysergide (a migraine medication), beta-blockers, and ergot alkaloids.
    *   **Malignancy:** Metastatic carcinomas (e.g., breast, prostate, colon), [[Lymphoma|lymphomas]], and sarcomas.
    *   **Infections & Inflammation:** Tuberculosis, histoplasmosis, or secondary to adjacent inflammation (e.g., pancreatitis, abdominal aortic aneurysm rupture).

> [!warning] Diagram Alert
> Flowchart illustrating the etiopathogenesis of Retroperitoneal Fibrosis, splitting into Idiopathic (IgG4-RD) and Secondary causes (Drugs, Malignancy, Infection, Radiation), culminating in Ureteral Compression.

**Pathogenesis of Primary Disease (IgG4-Related)**
The exact trigger is unknown, but it heavily involves an aberrant autoimmune response:
*   Stimulation of [[B cells]] and [[T cells]] leads to a dense infiltrate of [[lymphocytes]] and plasma cells.
*   These plasma cells predominantly secrete **IgG4 antibodies**.
*   The release of profibrotic cytokines (like TGF-beta) by inflammatory cells drives robust activation of [[Scleroderma|fibroblasts]], leading to massive collagen deposition.

**Morphological Features**

| Feature | Description |
| :--- | :--- |
| **Gross Appearance** | Presents as a poorly defined, firm, grayish-white, plaque-like fibrous mass. It typically originates at the level of the sacral promontory or lower lumbar vertebrae and wraps anteriorly to encase the aorta, inferior vena cava, and ureters. |
| **Early Microscopic Stage** | Active inflammation with a mixed infiltrate of lymphocytes, [[macrophages]], [[Neutrophil Structure and Function\|eosinophils]], and prominent **IgG4-positive plasma cells**. Obliterative phlebitis (venous occlusion by inflammation) is commonly seen. |
| **Late Microscopic Stage** | Reduced cellularity replaced by dense, hyalinized, and acellular **collagenous fibrous tissue**. The collagen bundles are arranged in a characteristic "storiform pattern" (cartwheel or whorled appearance). |

**Clinical Features**
The clinical presentation is largely dictated by the structures compressed by the advancing fibrotic mass:
1.  **Ureteral obstruction:** Bilateral or unilateral compression of the ureters leads to hydronephrosis, presenting with dull flank pain, lower back pain, and progressive [[Acute renal failure|renal failure]] (uraemia).
2.  **Vascular compression:** Compression of the inferior vena cava or iliac vessels can cause lower extremity oedema, claudication, or deep vein thrombosis (DVT).
3.  **Constitutional symptoms:** Malaise, weight loss, low-grade fever, and fatigue (due to the systemic inflammatory nature of the disease).

**Diagnosis**
*   **Laboratory:** Elevated acute phase reactants (ESR, CRP), deranged renal function tests (elevated urea and creatinine), and frequently elevated serum IgG4 levels.
*   **Imaging:** CT or MRI of the abdomen reveals a cohesive retroperitoneal mass tethering the aorta and drawing the ureters medially.
*   **Biopsy:** Essential to rule out an underlying malignancy (like desmoplastic carcinomas or lymphomas) and to confirm the presence of IgG4-positive plasma cells via immunohistochemistry.

**Mnemonic for Sclerosing Retroperitoneal Fibrosis:**
To remember the key associations and features, use the mnemonic **ORMOND**:
*   **O**bstructive uropathy (causes hydronephrosis)
*   **R**adiation & Rx (drugs like methysergide as secondary causes)
*   **M**alignancy (must always biopsy to rule out cancer)
*   **O**ld age (typically affects middle-aged to older adults)
*   **N**umerous IgG4-positive plasma cells
*   **D**ense fibrosis (whorled/storiform pattern)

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

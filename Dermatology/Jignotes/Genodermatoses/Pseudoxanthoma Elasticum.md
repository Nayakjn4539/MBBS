---
status: pending
tags: []
subject: Dermatology
topic: Genodermatoses
up: 243
---

# Pseudoxanthoma Elasticum

### Pseudoxanthoma Elasticum (PXE)

*Clinical Caveat: To ensure this medical note is comprehensive and exam-ready, the foundational etiology, pathophysiology, and clinical features have been supplemented with general medical knowledge outside the provided text (please independently verify). The specific therapeutic management and recent updates are directly cited from the provided source literature.*

#### Disease Overview & Genetics
*   **Definition:** Pseudoxanthoma elasticum (PXE) is a rare, progressive genodermatosis characterized by the aberrant mineralization and fragmentation of elastic fibers throughout the body.
*   **Inheritance:** Primarily autosomal recessive.
*   **Gene Defect:** Caused by mutations in the ABCC6 gene, which encodes an ATP-binding cassette transporter protein. 
*   **Pathogenesis:** Defective transporter function leads to reduced systemic levels of inorganic pyrophosphate (a potent mineralization inhibitor). This deficiency results in ectopic soft tissue calcification and the subsequent degradation of elastic tissue across multiple organ systems.

#### Clinical Manifestations
The disease primarily targets three distinct organ systems: the skin, the eyes, and the cardiovascular system.

**1. Cutaneous Findings**
*   **Primary Lesions:** Small, yellowish, asymptomatic papules that gradually coalesce into larger, reticulated plaques.
*   **Location:** Predominantly involves flexural areas such as the lateral neck, axillae, antecubital fossae, popliteal fossae, and groin.
*   **Appearance:** The affected skin loses its elasticity, becoming redundant, lax, and classically described as having a **"plucked chicken skin"** or Moroccan leather appearance.

**2. Ocular Findings**
*   **Angioid streaks:** Irregular, radiating, jagged lines extending outward from the optic disc. These represent breaks and pathological calcification in the elastic lamina of Bruch's membrane.
*   **Complications:** These breaks predispose patients to choroidal neovascularization, retinal hemorrhage, and progressive visual loss.

**3. Cardiovascular & Systemic Findings**
*   **Vascular:** Calcification of the internal elastic lamina of medium-sized arteries leads to premature [[atherosclerosis]], claudication, renovascular [[Systemic hypertension|hypertension]], and angina.
*   **Gastrointestinal:** Fragile, calcified submucosal vessels can lead to spontaneous gastrointestinal hemorrhage.

> [!warning] Diagram Alert
> A flowchart illustrating the ABCC6 gene mutation leading to decreased pyrophosphate, subsequent elastic fiber calcification, and branching into the three main clinical manifestations: skin (plucked chicken skin), eyes (angioid streaks), and vessels (GI bleeding/claudication).

#### Diagnosis & Histopathology
*   **Biopsy of Skin Lesions:** Demonstrates clumped, fragmented, and curled elastic fibers in the mid-dermis (often described pathologically as "raveled wool").
*   **Staining:** These fragmented fibers stain heavily with calcium stains (e.g., Von Kossa stain) and elastic stains (e.g., Verhoeff-Van Gieson stain).

#### Management & Therapeutics
Currently, there is no definitive therapy available to cure or directly treat the underlying cutaneous disease of pseudoxanthoma elasticum. Management is highly multidisciplinary and focuses on symptom control, preventing complications, and utilizing emerging systemic interventions:

| Treatment Modality | Indication & Clinical Rationale |
| :--- | :--- |
| **Dietary Modification** | Limiting dietary [[calcium]] and [[phosphorus]] to their minimal daily requirements is suggested by some data to be beneficial in mitigating abnormal soft tissue mineralization. |
| **Intravitreal bevacizumab** | A VEGF inhibitor used effectively by ophthalmologists to treat and manage vision-threatening choroidal neovascularization. |
| **[[Atorvastatin]]** | An emerging targeted therapy; studies in ABCC6 knock-out mouse models show that it actively counteracts aberrant soft tissue calcification, representing a promising future systemic treatment. |
| **Lifestyle & Surveillance** | Avoidance of head trauma/contact sports (due to retinal fragility), regular cardiovascular screening, and strict avoidance of NSAIDs/aspirin to reduce the risk of gastrointestinal hemorrhage. |

#### Exam Mnemonic
To easily remember the classic triad and management of **PXE**:
*   **P** - **P**lucked chicken skin (yellow papules on neck/flexures) & **P**hosphorus restriction
*   **X** - **X**-tra Calcium (ectopic calcification of elastic fibers)
*   **E** - **E**yes (Angioid streaks resulting in choroidal neovascularization)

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
